import json
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from config.constants import LLM_MODEL, MAX_REPLANS, MAX_STEP_RETRIES,OLLAMA_BASE

_llm = ChatOllama(model=LLM_MODEL, base_url=OLLAMA_BASE,format="json")

_SYSTEM = """
You are a reviewer. Given completed step results and the original query,
decide if the answer is complete or if more steps are needed.
Respond ONLY in JSON:
{
  "complete": true | false,
  "reason": "<why>",
  "final_answer": "<answer if complete, else null>"
}
"""

def reviewer_node(state: dict) -> dict:

    # ── Hard stop ──
    if state["replan_count"] >= MAX_REPLANS:
        partial = _summarize_partial(state["context"])
        return {"loop_error": f"Max replans ({MAX_REPLANS}) reached.",
                "final_answer": partial}

    # ── Step failed ──
    if state.get("failed_step"):
        if state["step_retry_count"] < MAX_STEP_RETRIES:
            return {
                "step_retry_count": state["step_retry_count"] + 1,
                "failed_step": None      # router will re-dispatch same step
            }
        return {"needs_replan": True, "failed_step": None}

    # ── Step succeeded — accumulate context ──
    updated_ctx = state["context"] + state["step_results"]
    next_step   = state["current_step"] + 1

    # ── All steps done — ask LLM if answer is complete ──
    if next_step >= len(state["plan"]):
        verdict = _review(state["query"], updated_ctx)
        if verdict["complete"]:
            return {"context": updated_ctx,
                    "final_answer": verdict["final_answer"]}
        # LLM says incomplete even after all steps → replan
        return {"context": updated_ctx, "needs_replan": True,
                "failed_step": None}

    # ── More steps remain ──
    return {
        "context":           updated_ctx,
        "current_step":      next_step,
        "step_retry_count":  0,
    }


def _review(query: str, context: list) -> dict:
    msg = HumanMessage(content=f"Query: {query}\nResults: {json.dumps(context)}")
    res = _llm.invoke([SystemMessage(content=_SYSTEM), msg])
    return json.loads(res.content)


def _summarize_partial(context: list) -> str:
    if not context:
        return "No results collected before hard stop."
    results = [f"[{r['domain']}]: {r.get('result','')}" for r in context]
    return "Partial answer:\n" + "\n".join(results)