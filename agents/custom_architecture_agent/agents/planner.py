import json
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from registry.domain_registry import get_registry_prompt
from config.constants import LLM_MODEL, OLLAMA_BASE

_llm = ChatOllama(model=LLM_MODEL, base_url=OLLAMA_BASE, format="json")

_SYSTEM = f"""
You are a planner. Decompose the user query into ordered steps.

You MUST always respond with a JSON object in this exact format:
{{
  "steps": [
    {{
      "step": 1,
      "task": "<what to do>",
      "domains": ["<domain>"],
      "mode": "sequential",
      "status": "pending"
    }},
    {{
      "step": 2,
      "task": "<what to do>",
      "domains": ["<domain1>", "<domain2>"],
      "mode": "parallel",
      "status": "pending"
    }}
  ]
}}

Rules:
- ALWAYS wrap steps in a "steps" key — never return a single object or bare array
- ALWAYS produce at least 1 step
- parallel  : domains can answer independently at the same time
- sequential: output of domain1 feeds into domain2
- If no skill matches, assign the closest domain from registry
- Do NOT include any explanation, markdown, or text outside the JSON

{get_registry_prompt()}
"""


def _parse_plan(raw: str) -> list:
    """Robust parser — handles dict, wrapped, bare array, single step."""
    parsed = json.loads(raw)

    # {"steps": [...]}  ← expected
    if isinstance(parsed, dict) and "steps" in parsed:
        plan = parsed["steps"]

    # bare array [...]
    elif isinstance(parsed, list):
        plan = parsed

    # single step dict {"step":1, "task":...}  ← model misbehaved
    elif isinstance(parsed, dict) and "step" in parsed:
        plan = [parsed]

    # unknown wrapper — try to find any list value
    elif isinstance(parsed, dict):
        lists = [v for v in parsed.values() if isinstance(v, list)]
        plan  = lists[0] if lists else []

    else:
        plan = []

    # if items are still dicts-not-in-list (single step smuggled in a key)
    normalized = []
    for i, item in enumerate(plan):
        if isinstance(item, dict):
            item.setdefault("step",   i + 1)
            item.setdefault("mode",   "sequential")
            item.setdefault("status", "pending")
            item.setdefault("domains", [])
            normalized.append(item)

    return normalized


def planner_node(state: dict) -> dict:
    is_replan = state.get("needs_replan", False)

    if is_replan:
        user_msg = f"""
Original query   : {state['query']}
Completed context: {json.dumps(state['context'], indent=2)}
Failed step      : {json.dumps(state['failed_step'], indent=2)}

Replan remaining steps only.
Return a JSON object with a "steps" key containing an array of step objects.
"""
    else:
        user_msg = (
            f"{state['query']}\n\n"
            "Return a JSON object with a \"steps\" key containing an array of step objects."
        )

    messages = [SystemMessage(content=_SYSTEM), HumanMessage(content=user_msg)]
    response  = _llm.invoke(messages)

    try:
        new_plan = _parse_plan(response.content)
    except (json.JSONDecodeError, Exception) as e:
        # last resort — single fallback step so pipeline doesn't halt
        print(f"[planner] parse error: {e}\nRaw: {response.content}")
        new_plan = [{
            "step":    1,
            "task":    state["query"],
            "domains": ["support"],   # safest fallback domain
            "mode":    "sequential",
            "status":  "pending"
        }]

    if is_replan:
        completed = state["plan"][:state["current_step"]]
        return {
            "plan":                completed + new_plan,
            "needs_replan":        False,
            "step_retry_count":    0,
            "domain_retry_counts": {},
            "replan_count":        state["replan_count"] + 1,
        }

    return {
        "plan":                new_plan,
        "current_step":        0,
        "replan_count":        0,
        "step_retry_count":    0,
        "domain_retry_counts": {},
        "context":             [],
    }
