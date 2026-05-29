from typing import TypedDict, Any


class AgentState(TypedDict):
    # ── Input ──────────────────────────────────────────────────────────────────
    user_query: str

    # ── Conversation history (role/content pairs) ──────────────────────────────
    messages: list[dict[str, str]]

    # ── Task tracking ─────────────────────────────────────────────────────────
    completed_tasks: list[dict[str, Any]]   # [{task, agent, result}, ...]
    current_task: str | None
    next_agent: str | None
    current_agent: str | None

    # ── Domain agent result (set by domain node, consumed by review) ───────────
    last_result: str | None

    # ── Terminal state ─────────────────────────────────────────────────────────
    final_answer: str | None

    # ── Safety counter ─────────────────────────────────────────────────────────
    iteration: int