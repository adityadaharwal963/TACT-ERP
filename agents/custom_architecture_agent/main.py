import asyncio
from fastapi import FastAPI
from pydantic import BaseModel
from graph.pipeline import build_graph

app_api = FastAPI()
graph   = build_graph()


class QueryRequest(BaseModel):
    query: str


@app_api.post("/agent")
async def agent_endpoint(request: QueryRequest):
    initial_state = {
        "query":               request.query,
        "chat_history":        [],
        "plan":                [],
        "current_step":        0,
        "context":             [],
        "step_results":        [],
        "active_step":         None,
        "failed_step":         None,
        "final_answer":        None,
        "loop_error":          None,
        "needs_replan":        False,
        "replan_count":        0,
        "step_retry_count":    0,
        "domain_retry_counts": {},
    }

    result = await graph.ainvoke(initial_state)

    # ── Build background trace for evaluation ──
    trace = []

    for i, step in enumerate(result.get("plan", [])):
        step_results = [
            r for r in result.get("context", [])
            if r.get("domain") in step.get("domains", [])
        ]
        trace.append({
            "step":        step["step"],
            "task":        step["task"],
            "domains":     step["domains"],
            "mode":        step["mode"],
            "results":     step_results,
        })

    background = {
        "plan":          result.get("plan", []),
        "steps_trace":   trace,
        "replan_count":  result.get("replan_count", 0),
        "loop_error":    result.get("loop_error"),
        "context":       result.get("context", []),   # raw domain results
    }

    return {
        "final_answer": result.get("final_answer") or result.get("loop_error"),
        "chat_history": background,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app_api", host="0.0.0.0", port=9000)