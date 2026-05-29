from langgraph.graph import StateGraph, END
from state.pipeline_state import PipelineState
from agents.planner        import planner_node
from agents.router         import router_node
from agents.domain_executor import domain_executor_node
from agents.reviewer       import reviewer_node


def build_graph():
    g = StateGraph(PipelineState)

    g.add_node("planner",  planner_node)
    g.add_node("router",   router_node)
    g.add_node("domain",   domain_executor_node)
    g.add_node("reviewer", reviewer_node)

    g.set_entry_point("planner")
    g.add_edge("planner", "router")
    g.add_edge("router",  "domain")
    g.add_edge("domain",  "reviewer")

    g.add_conditional_edges("reviewer", _reviewer_router)

    return g.compile()


def _reviewer_router(state: dict) -> str:
    if state.get("final_answer") or state.get("loop_error"):
        return END
    if state.get("needs_replan"):
        return "planner"
    return "router"      # next step or retry same step