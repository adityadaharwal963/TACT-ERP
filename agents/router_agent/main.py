from fastapi import FastAPI
from graph import graph
from pydantic import BaseModel
app = FastAPI()

class AgentRequest(BaseModel):
    query: str
    
async def run(user_query: str) -> dict:
    """
    Invoke the agent graph and return final_answer + full message history.
    """
    initial_state = {
        "user_query":      user_query,
        "messages":        [{"role": "user", "content": user_query}],
        "completed_tasks": [],
        "current_task":    None,
        "next_agent":      None,
        "last_result":     None,
        "final_answer":    None,
        "iteration":       0,
    }
 
    result = await graph.ainvoke(initial_state)
 
    return {
        "final_answer": result.get("final_answer"),
        "chat_history":     result.get("messages", []),
    }
 
@app.post("/agent")
async def handle(req: AgentRequest):
    return await run(req.query)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9000, timeout_keep_alive=2000)