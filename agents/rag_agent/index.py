import faiss
import numpy as np
import logging
from sentence_transformers import SentenceTransformer
from fastmcp import Client
from config import MCP_URLS, TOP_K, THRESHOLD

logger = logging.getLogger(__name__)

_index = None
_tool_names = None
_raw_tools = None
_model = None

mcp_clients = {url: Client(url) for url in MCP_URLS}

async def build_index():
    global _index, _tool_names, _raw_tools, _model

    all_tools = []
    for url, client in mcp_clients.items():
        try:
            async with client:
                tools = await client.list_tools()
            for t in tools:
                t._source_url = url
            all_tools.extend(tools)
            logger.info(f"Fetched {len(tools)} tools from {url}")
        except Exception as e:
            logger.error(f"Failed to fetch tools from {url}: {e}")

    if not all_tools:
        raise RuntimeError("No tools fetched from any MCP server.")

    _raw_tools = all_tools
    _tool_names = [t.name for t in all_tools]
    descs = [t.description for t in all_tools]

    try:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
        embeddings = _model.encode(descs, normalize_embeddings=True)
        index = faiss.IndexFlatIP(embeddings.shape[1])
        index.add(np.array(embeddings, dtype=np.float32))
        _index = index
        logger.info(f"Index built with {len(_tool_names)} tools.")
    except Exception as e:
        raise RuntimeError(f"Failed to build FAISS index: {e}")


def retrieve_tools(query: str):
    vec = _model.encode([query], normalize_embeddings=True)
    scores, indices = _index.search(np.array(vec, dtype=np.float32), TOP_K)
    selected_names = {
        _tool_names[i]
        for score, i in zip(scores[0], indices[0])
        if score >= THRESHOLD
    }
    # default find_skill is always there
    selected_names.add("find_skill")
    return [t for t in _raw_tools if t.name in selected_names]