from typing import TypedDict, Optional

class StepResult(TypedDict):
    domain: str
    status: str        # "ok" | "fail"
    result: Optional[str]
    reason: Optional[str]

class PlanStep(TypedDict):
    step: int
    task: str
    domains: list[str]
    mode: str          # "parallel" | "sequential"
    status: str        # "pending" | "done" | "failed"

class PipelineState(TypedDict):
    query: str
    plan: list[PlanStep]
    current_step: int
    context: list[StepResult]      # all accumulated results
    step_results: list[StepResult] # current step only (reset per step)
    active_step: Optional[PlanStep]
    failed_step: Optional[PlanStep]
    final_answer: Optional[str]
    loop_error: Optional[str]
    needs_replan: bool
    chat_history: list[dict]
    # counters
    replan_count: int
    step_retry_count: int
    domain_retry_counts: dict[str, int]  # {"finance": 1}