from langgraph.graph import StateGraph, END

from state import AgentState
from nodes.router import router_node
from nodes.review import review_node
from nodes.domain import build_all_domain_nodes


def build_graph():
    domain_nodes = build_all_domain_nodes()   # {name: async node fn}

    builder = StateGraph(AgentState)

    # ── Static nodes ──────────────────────────────────────────────────────────
    builder.add_node("router", router_node)
    builder.add_node("review", review_node)

    # ── Dynamic domain nodes ──────────────────────────────────────────────────
    for name, fn in domain_nodes.items():
        builder.add_node(name, fn)
        builder.add_edge(name, "review")      # every domain → review

    # ── Edges ─────────────────────────────────────────────────────────────────
    builder.set_entry_point("router")

    builder.add_conditional_edges(
        "router",
        lambda s: END if s.get("final_answer") else s.get("next_agent", END),
    )

    builder.add_edge("review", "router")      # review always → router

    return builder.compile()


# Singleton compiled graph
graph = build_graph()