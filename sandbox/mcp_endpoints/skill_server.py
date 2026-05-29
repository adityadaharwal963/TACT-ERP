from fastmcp import FastMCP
import json
import httpx
import logging
import os
from dotenv import load_dotenv
from typing import Annotated

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://host.docker.internal:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")

mcp = FastMCP("Skills")

INPUT_FILE ="./workflow_skills.json"
_skills = {}
with open(INPUT_FILE, 'r', encoding='utf-8') as f:
    skills = json.load(f)
    for skill in skills:
        _skills[skill.get("skill_name")] = skill    

logger = logging.getLogger(__name__)

async def call_ollama(messages: list, tools: list = None) -> dict:
    try:
        async with httpx.AsyncClient(timeout=2000) as client:
            payload = {
                "model": OLLAMA_MODEL,
                "messages": messages,
                "stream": False
            }
            if tools:
                payload["tools"] = tools
                
            response = await client.post(f"{OLLAMA_URL}/api/chat", json=payload)
            if response.status_code == 400:
                logger.error(f"Ollama 400 Bad Request Detail: {response.text}")
            response.raise_for_status()
            return response.json()["message"]
    except Exception as e:
        logger.error(f"Ollama call failed: {e}")
        raise

@mcp.tool
async def find_skill(
    query: Annotated[str, "The search query from the user's request"]
):
    """Use agent skills to extend task-specific capabilities."""

    skill_lines = []

    for skill in _skills.values():
        skill_lines.append(
            f"|{skill.get('skill_name')}:{skill.get('title')}|"
        )

    _skill_list = "\n".join(skill_lines)

    prompt = f"""
You are a skills selector agent.

Give best skill_name that matches the given user query.

---
skill_name : description
---
{_skill_list}
---

Only return skill_name — no explanation, no other text.
If no relevant skill is found return "not_relevant"
"""

    messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": query}
    ]

    response = await call_ollama(messages)

    skill_name = response.get("content", "").strip()

    if "not_relevant" in skill_name.lower():
        return {
            "name": "No skill found",
            "title": "",
            "steps": []
        }

    skill = _skills.get(skill_name)

    if not skill:
        return {
            "name": "No skill found",
            "title": "",
            "steps": []
        }
    logger.info(skill_name)
    return {
        "name": skill_name,
        "title": skill.get("title", ""),
        "steps": skill.get("steps", [])
    }

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=9010)