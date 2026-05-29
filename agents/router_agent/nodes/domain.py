from langchain_ollama import ChatOllama
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

from config import (
    MCP_SERVERS,
    OLLAMA_BASE_URL,
    OLLAMA_MODEL,
    OLLAMA_TEMPERATURE,
)

from domain_registry import DOMAIN_REGISTRY

from prompts import domain_system_prompt, domain_user_prompt
from state import AgentState


def _make_mcp_config(mcp_key: str) -> dict:
    """Build MultiServerMCPClient config for a single domain MCP."""
    return {
        mcp_key: {
            "url":       MCP_SERVERS[mcp_key],
            "transport": "streamable_http",
        }
    }


def build_domain_node(domain_name: str):
    """
    Returns an async LangGraph node function for the given domain.
    Each call creates a fresh MCP client session scoped to that invocation.
    """
    meta = DOMAIN_REGISTRY[domain_name]
    mcp_key = meta["mcp_key"]
    description = meta["description"]
    system_prompt = domain_system_prompt(domain_name, description)

    llm = ChatOllama(
        base_url=OLLAMA_BASE_URL,
        model=OLLAMA_MODEL,
        temperature=OLLAMA_TEMPERATURE,
    )

    async def node(state: AgentState) -> dict:
        task = state.get("current_task", "")
        if mcp_key is None:
            # No MCP — plain LLM call
            response = await llm.ainvoke([
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": domain_user_prompt(task,state.get("user_query",""))},
            ])
            return {"last_result": response.content}
        
        mcp_client = MultiServerMCPClient(_make_mcp_config(mcp_key))
        tools = await mcp_client.get_tools()

        agent = create_agent(
                model=llm,
                tools=tools,
                system_prompt=system_prompt,
            )

        result = await agent.ainvoke({
                "messages": [{"role": "user", "content": domain_user_prompt(task,state.get("user_query",""))}]
        })

        agent_message = result["messages"]

        domain_msgs=[
            {
                "role": m.type,
                "node": domain_name,
                "content": m.content if isinstance(m.content, str) else str(m.content)
            } for m in agent_message
        ]
        # Extract last AI message as the result
        last_message = result["messages"][-1]
        result_text = (
            last_message.content
            if hasattr(last_message, "content")
            else str(last_message)
        )

        return {
            "last_result": result_text,
            "messages": state["messages"]+domain_msgs,
            }

    # Give the node a readable name for LangGraph tracing
    node.__name__ = f"{domain_name}_node"
    return node


def build_all_domain_nodes() -> dict:
    """Returns {domain_name: node_fn} for every entry in DOMAIN_REGISTRY."""
    return {name: build_domain_node(name) for name in DOMAIN_REGISTRY}