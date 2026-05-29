from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from config.constants import LLM_MODEL, OLLAMA_BASE

async def build_domain_agent(domain: str, mcp_url: str = None):
    """Factory: creates a ReAct agent wired to a single domain MCP."""
    llm   = ChatOllama(model=LLM_MODEL, base_url=OLLAMA_BASE)
    if not mcp_url:
        return create_agent(model=llm)
    client = MultiServerMCPClient({
        domain: {"url": mcp_url, "transport": "streamable_http"}
    })
    tools = await client.get_tools()
    
    return create_agent(model=llm, tools=tools)


def build_planner_llm():
    return ChatOllama(model=LLM_MODEL, base_url=OLLAMA_BASE)
    
def build_reviewer_llm():
    return ChatOllama(model=LLM_MODEL, base_url=OLLAMA_BASE)