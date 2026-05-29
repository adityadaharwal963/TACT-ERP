import logging
from index import _raw_tools, mcp_clients

logger = logging.getLogger(__name__)

def to_ollama_tool(t) -> dict:
    return {
        "type": "function",
        "function": {
            "name": t.name,
            "description": t.description,
            "parameters": t.inputSchema
        }
    }

async def execute_tool(tool_name: str, arguments: dict):
    tool = next((t for t in _raw_tools if t.name == tool_name), None)
    if tool is None:
        raise ValueError(f"Tool '{tool_name}' not found.")

    client = mcp_clients.get(tool._source_url)
    if client is None:
        raise ValueError(f"No client for '{tool._source_url}'.")

    try:
        async with client:
            result = await client.call_tool(tool_name, arguments)
        return result
    except Exception as e:
        logger.error(f"Tool execution failed [{tool_name}]: {e}")
        raise