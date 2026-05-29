from typing import Literal

from langchain_ollama import ChatOllama
from pydantic import BaseModel
import logging
from config import (
    OLLAMA_BASE_URL,
    OLLAMA_MODEL,
    OLLAMA_TEMPERATURE,
    MAX_ITERATIONS,
)
from prompts import router_system_prompt, router_user_prompt
from state import AgentState
logger = logging.getLogger(__name__)

# ─── Structured output schema ──────────────────────────────────────────────────
class RouterDecision(BaseModel):
    type: Literal["task", "done"]
    task: str | None = None           # next task description (if type == "task")
    agent: str | None = None          # domain agent name   (if type == "task")
    final_answer: str | None = None   # full answer         (if type == "done")


# ─── LLM (initialised once) ───────────────────────────────────────────────────
_llm = ChatOllama(
    base_url=OLLAMA_BASE_URL,
    model=OLLAMA_MODEL,
    temperature=OLLAMA_TEMPERATURE,
)
_structured_llm = _llm.with_structured_output(RouterDecision)


# ─── Node ─────────────────────────────────────────────────────────────────────
def router_node(state: AgentState) -> dict:
    iteration = state.get("iteration", 0)

    # Safety: force completion if max iterations exceeded
    if iteration >= MAX_ITERATIONS:
        completed = state.get("completed_tasks", [])
        summary = "\n".join(
            f"- {t['task']}: {t['result']}" for t in completed
        )
        fallback_answer = (
            f"Reached maximum steps ({MAX_ITERATIONS}). "
            f"Partial results:\n{summary}"
        )
        return {
            "final_answer": fallback_answer,
            "messages": state.get("messages", []) + [
                {"role": "assistant", "content": fallback_answer}
            ],
        }

    messages = [
        {"role": "system", "content": router_system_prompt()},
        {"role": "user",   "content": router_user_prompt(state)},
    ]

    decision: RouterDecision = _structured_llm.invoke(messages)
    print(str(decision))
    if decision.type == "done":
        return {
            "final_answer": decision.final_answer,
            "next_agent":   None,
            "current_agent":   None,
            "current_task": None,
            "iteration":    iteration + 1,
            "messages": state.get("messages", []) + [
                {"role": "assistant", "content": decision.final_answer}
            ],
        }

    return {
        "current_task": decision.task,
        "next_agent":   decision.agent,
        "current_agent":   decision.agent,
        "final_answer": None,
        "iteration":    iteration + 1,
        "messages": state.get("messages", []) + [
            {
                "role":    "assistant",
                "node": "router",
                "content": f"[Router] Next task → [{decision.agent}] {decision.task}",
            }
        ],
    }