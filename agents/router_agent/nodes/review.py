from state import AgentState


def review_node(state: AgentState) -> dict:
    """
    Lightweight review node.
    - Appends the last task + result to completed_tasks.
    - Appends a tool message to messages.
    - Always routes back to router.
    """
    task_entry = {
        "task":   state.get("current_task", ""),
        "agent":  state.get("current_agent", ""),
        "result": state.get("last_result", ""),
    }

    print({
        "task":   state.get("current_task", ""),
        "next_agent":  state.get("next_agent", ""),
        "current_agent":  state.get("current_agent", ""),
        "result": state.get("last_result", ""),
    }
    )
    return {
        "completed_tasks": state.get("completed_tasks", []) + [task_entry],
        "last_result": None,   # clear for next round
        "messages": state.get("messages", []) + [
            {
                "role":    "tool",
                "node": "reviewer",
                "content": (
                    f"[{task_entry['agent']}] {task_entry['task']}\n"
                    f"Result: {task_entry['result']}"
                ),
            }
        ],
    }