import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from config import MCP_SERVERS, OLLAMA_URL, OLLAMA_MODEL
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.runnables import RunnableConfig
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage, AIMessage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
app = FastAPI()


class AgentRequest(BaseModel):
    query: str
    max_iterations: int = 15


@app.post("/agent")
async def run_agent(request: AgentRequest):
    try:
        mcp_config = {
            f"server_{i}": {"transport": "streamable_http", "url": url}
            for i, url in enumerate(MCP_SERVERS)
        }

        client = MultiServerMCPClient(mcp_config)
        tools = await client.get_tools()

        system_prompt = (
                "You are an autonomous agent that completes tasks step by step using tools.\n\n"
                "RULES:\n"
                "1. Call ONE tool at a time. Wait for the result before calling the next tool.\n"
                "2. After receiving a tool result, decide: do you need another tool, or do you have enough to answer?\n"
                "3. Once you have all the information needed, write your final answer clearly and STOP — do not call any more tools.\n"
                "4. Never guess or fabricate tool results. Only use what tools return.\n"
                "5. If a tool fails or returns no useful data, try an alternative approach or explain why the task cannot be completed.\n\n"
                f"You have a maximum of {request.max_iterations} tool calls. Use them efficiently."
            )

        llm = ChatOllama(
            model=OLLAMA_MODEL,
            base_url=OLLAMA_URL,
            timeout=600,
            # Key: disable any token streaming that can cause mid-thought truncation
            num_predict=4096,
        )

        agent = create_agent(llm, tools=tools, system_prompt=system_prompt)

        logger.info(f"Starting agent for query: {request.query!r}")

        response = await agent.ainvoke(
                {"messages": [HumanMessage(content=request.query)]},
                config=RunnableConfig(
                    recursion_limit=request.max_iterations * 2,
                ),
        )

        # ── Parse response ──────────────────────────────────────────────
        messages = []
        tool_call_map: dict[str, dict] = {}   # tool_call_id -> call record
        executed_calls = []
        final_answer = ""

        for msg in response["messages"]:
            if isinstance(msg, HumanMessage):
                messages.append({"role": "user", "content": str(msg.content)})

            elif isinstance(msg, AIMessage):
                # Skip pure "thinking" messages with no content and no tool calls
                has_content = bool(msg.content and str(msg.content).strip())
                has_tools = bool(msg.tool_calls)

                if not has_content and not has_tools:
                    logger.debug("Skipping empty AIMessage (thinking step)")
                    continue

                if has_content:
                    messages.append({"role": "assistant", "content": str(msg.content)})

                if has_tools:
                    for tc in msg.tool_calls:
                        record = {
                            "tool": tc["name"],
                            "arguments": tc["args"],
                            "result": None,
                        }
                        executed_calls.append(record)
                        tool_call_map[tc["id"]] = record  # track by id

                # Final answer = last AIMessage with content and no tool calls
                if has_content and not has_tools:
                        final_answer = str(msg.content)

            elif isinstance(msg, ToolMessage):
                messages.append({"role": "tool", "content": str(msg.content), "tool_name": msg.name})

                # Match result back to the originating call by tool_call_id
                if msg.tool_call_id in tool_call_map:
                    tool_call_map[msg.tool_call_id]["result"] = str(msg.content)
                else:
                    # Fallback: fill the most recent unfilled call
                    for call in reversed(executed_calls):
                        if call["result"] is None:
                            call["result"] = str(msg.content)
                            break

        logger.info(
            f"Agent finished. Steps: {len(executed_calls)}, "
            f"Final answer length: {len(final_answer)}"
        )

        return {
            "final_answer": final_answer,
            "chat_history": messages,
        }

    except Exception as e:
        logger.error(f"Error during agent execution: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9000)