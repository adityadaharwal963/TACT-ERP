from config import DOMAIN_REGISTRY
from state import AgentState
import logging

logger = logging.getLogger(__name__)

def _domain_descriptions() -> str:
    """Build a formatted list of available domain agents for the router prompt."""
    lines = []
    for name, meta in DOMAIN_REGISTRY.items():
        capabilities = str(meta['capabilities'])
        lines.append(f"  - {name}: {meta['description'] } capabilities : {capabilities}")
    return "\n".join(lines)


def router_system_prompt() -> str:
    return f"""You are an intelligent router agent.
Your job is to break a user query into sequential tasks and assign each to the right domain agent.

Available domain agents:
{_domain_descriptions()}

Rules:
- Generate ONE task at a time based on the user query and what has already been completed.
- Each task must be assigned to exactly one domain agent from the list above.
- After each completed task you will be called again with updated history — decide the next task or declare done.
- When all information needed to answer the user is gathered, set type = "done" and write the final answer.
- final_answer must be a complete, human-readable response to the original user query.
- If a task fails, decide whether to retry, skip, or answer with partial data.

Respond only with the structured output format — no extra text.
"""


def router_user_prompt(state: AgentState) -> str:
    history_lines = []
    for entry in state.get("completed_tasks", []):
        history_lines.append(
            f"  Task : {entry['task']}\n"
            f"  Agent: {entry['agent']}\n"
            f"  Result: {entry['result']}\n"
        )
    history_str = "\n".join(history_lines) if history_lines else "  (none yet)"

    return f"""User query: {state['user_query']}

Completed tasks so far:
{history_str}

Based on the user query above, generate the next specific, actionable task. The task must include all relevant details from the user query (names,IDs,values,actions).
Do Not ask for information that is already in present in user query.
"""


def domain_system_prompt(domain: str, description: str) -> str:
    return f"""You are the {domain} domain agent.
Your responsibility: {description}

You have access to MCP tools for your domain. Use them to complete the assigned task.
Return a clear, concise result that the router can use to plan the next step.
"""


def domain_user_prompt(task: str,user_query: str) -> str:
    return f""" Original user request : {user_query}
Complete this task using your available tools:\n\n{task}
All information needed is either in task or the original request above. Do Not ask the user for clasrification.
"""