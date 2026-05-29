import asyncio
from config.mcp_servers import MCP_SERVERS
from config.constants import MAX_DOMAIN_RETRIES
from agents.base_agent import build_domain_agent

# Build all agents once at startup
_AGENTS = {
    domain: build_domain_agent(domain, url)
    for domain, url in MCP_SERVERS.items()
    if domain != "skill"   # skill MCP is for planner only
}


async def _run_single_domain(domain: str, task: str,
                              context: list, retry_counts: dict) -> dict:
    retries = retry_counts.get(domain, 0)
    if retries >= MAX_DOMAIN_RETRIES:
        return {"domain": domain, "status": "fail",
                "reason": "max_domain_retries_exceeded", "result": None}
    try:
        agent  = _AGENTS[domain]
        result = await agent.ainvoke({
            "messages": [{"role": "user",
                          "content": f"Task: {task}\nContext: {context}"}]
        })
        return {"domain": domain, "status": "ok",
                "result": result["messages"][-1].content, "reason": None}
    except Exception as e:
        retry_counts[domain] = retries + 1
        return {"domain": domain, "status": "fail",
                "reason": str(e), "result": None}


async def domain_executor_node(state: dict) -> dict:
    step          = state["active_step"]
    domains       = step["domains"]
    mode          = step["mode"]
    context       = state["context"]
    retry_counts  = state["domain_retry_counts"].copy()
    results       = []

    if mode == "parallel":
        tasks   = [_run_single_domain(d, step["task"], context, retry_counts)
                   for d in domains]
        results = await asyncio.gather(*tasks)
        results = list(results)

    elif mode == "sequential":
        running_ctx = context.copy()
        for domain in domains:
            res = await _run_single_domain(domain, step["task"],
                                           running_ctx, retry_counts)
            results.append(res)
            if res["status"] == "fail":
                break
            running_ctx.append(res)   # feed output forward

    failed = any(r["status"] == "fail" for r in results)

    return {
        "step_results":        results,
        "failed_step":         step if failed else None,
        "domain_retry_counts": retry_counts,
    }