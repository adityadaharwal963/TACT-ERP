import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langchain_core.runnables import RunnableConfig
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from index import build_index, retrieve_tools  # your rag module
from contextlib import asynccontextmanager
from config import MCP_URLS, OLLAMA_URL, OLLAMA_MODEL
import httpx

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# 1. Define lifespan function
@asynccontextmanager
async def lifespan(app: FastAPI):
        await build_index()
        logger.info("RAG index ready.")
        yield
        logger.info("Shutting down...")

# 2. Pass lifespan to FastAPI app
app = FastAPI(lifespan=lifespan)


class AgentRequest(BaseModel):
    query: str
    max_iterations: int = 15


@app.post("/agent")
async def run_agent(request: AgentRequest):
    try:
        # ── Step 1: RAG retrieve relevant tools ──────────────────────────
        raw_tools = retrieve_tools(request.query)
        selected_names = {t.name for t in raw_tools}
        logger.info(f"RAG selected tools: {selected_names}")

        # ── Step 2: Group selected tools by their source MCP URL ─────────
        # raw_tools have _source_url set during build_index()
        url_to_tools: dict[str, list] = {}
        for t in raw_tools:
            url_to_tools.setdefault(t._source_url, []).append(t.name)

        # ── Step 3: Connect only to relevant MCP servers and filter tools ─
        mcp_config = {
            f"server_{i}": {
                "transport": "streamable_http",
                "url": url,
            }
            for i, url in enumerate(url_to_tools.keys())
        }

        client = MultiServerMCPClient(mcp_config)
        all_lc_tools = await client.get_tools()

        # Filter to only RAG-selected tools
        tools = [t for t in all_lc_tools if t.name in selected_names]
        logger.info(f"Passing {len(tools)} tools to agent: {[t.name for t in tools]}")
        if not tools:
            logger.info("No tools matched, running LLM directly.")
            simple_response = await llm.ainvoke([HumanMessage(content=request.query)])
            return {
                "tool_calls": [],
                "final_answer": str(simple_response.content),
                "chat_history": [
                    {"role": "user", "content": request.query},
                    {"role": "assistant", "content": str(simple_response.content)},
                ],
                "rag_selected_tools": [],
            }

        # ── Step 4: Build agent ───────────────────────────────────────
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
                num_predict=4096,
                client_kwargs={"timeout": httpx.Timeout(connect=10, read=300, write=30, pool=10)},
        )

        agent = create_agent(
            model=llm,
            tools=tools, 
            system_prompt=system_prompt)

        response = await agent.ainvoke(
                {"messages": [HumanMessage(content=request.query)]},
                config=RunnableConfig(recursion_limit=request.max_iterations * 2),
        )

        # ── Step 5: Parse response ────────────────────────────────────────
        from langchain_core.messages import AIMessage, ToolMessage

        messages = []
        tool_call_map: dict[str, dict] = {}
        executed_calls = []
        final_answer = ""

        for msg in response["messages"]:
            if isinstance(msg, HumanMessage):
                messages.append({"role": "user", "content": str(msg.content)})

            elif isinstance(msg, AIMessage):
                has_content = bool(msg.content and str(msg.content).strip())
                has_tools = bool(msg.tool_calls)

                if not has_content and not has_tools:
                    continue

                if has_content:
                    messages.append({"role": "assistant", "content": str(msg.content)})

                if has_tools:
                    for tc in msg.tool_calls:
                        record = {"tool": tc["name"], "arguments": tc["args"], "result": None}
                        executed_calls.append(record)
                        tool_call_map[tc["id"]] = record

                if has_content and not has_tools:
                    final_answer = str(msg.content)

            elif isinstance(msg, ToolMessage):
                messages.append({"role": "tool", "content": str(msg.content), "tool_name": msg.name})
                if msg.tool_call_id in tool_call_map:
                    tool_call_map[msg.tool_call_id]["result"] = str(msg.content)
                else:
                    for call in reversed(executed_calls):
                        if call["result"] is None:
                            call["result"] = str(msg.content)
                            break

        return {
            "final_answer": final_answer,
            "chat_history": messages,
            "tool_calls": executed_calls
        }

    except Exception as e:
        logger.error(f"Agent error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9000, timeout_keep_alive=600)