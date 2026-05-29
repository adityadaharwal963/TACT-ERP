from registry.domain_registry import infer_domain

def router_node(state: dict) -> dict:
    print(state)
    step = state["plan"][state["current_step"]]

    # Ensure all assigned domains are valid; fallback if empty
    if not step.get("domains"):
        step["domains"] = [infer_domain(step["task"])]

    return {
        "active_step": step,
        "step_results": []
    }