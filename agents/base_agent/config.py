import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma4:e4b")
# List of MCP server URLs separated by commas
MCP_SERVERS = os.getenv("MCP_SERVERS", "").split(",")