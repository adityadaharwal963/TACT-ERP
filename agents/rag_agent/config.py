import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
# List of MCP server URLs separated by commas
MCP_URLS = os.getenv("MCP_URLS", "http://localhost:8080/hr/mcp,http://localhost:8080/customer/mcp").split(",")

TOP_K = int(os.getenv("TOP_K", "5"))
THRESHOLD = float(os.getenv("THRESHOLD", "0.3"))