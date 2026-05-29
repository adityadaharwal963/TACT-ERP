import os
from dotenv import load_dotenv

load_dotenv()
MAX_REPLANS        = 3
MAX_STEP_RETRIES   = 2
MAX_DOMAIN_RETRIES = 2
LLM_MODEL          = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
OLLAMA_BASE = os.getenv("OLLAMA_URL", "http://localhost:11434")