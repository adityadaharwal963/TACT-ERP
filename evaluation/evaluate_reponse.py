import json
import requests
import os
import dotenv
import httpx
import logging
dotenv.load_dotenv()

# --- Configuration ---
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma4:31b")
LEVEL = os.getenv("LEVEL")
QUERIES_FILE = f"response/level{LEVEL}_queries"
INPUT_FILE = f"response/base/level{LEVEL}_response.json"
OUTPUT_FILE = f"result/base/level{LEVEL}_result.json"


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


def append_to_json(file_path, new_data):
    """
    Appends a new result to a JSON list saved on disk.
    If the file doesn't exist, it creates a new list.
    """
    data_list = []
    
    # 1. Load existing data if file exists
    if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
        with open(file_path, 'r', encoding='utf-8') as f:
            try:
                data_list = json.load(f)
            except json.JSONDecodeError:
                # Handle cases where the file might be corrupted
                data_list = []

    # 2. Append the new response
    data_list.append(new_data)

    # 3. Save back to the file (Atomic write simulation)
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data_list, f, indent=2)

def run_agent_tasks():
    # Load your input schema
    try:
        with open(INPUT_FILE, 'r', encoding='utf-8') as f:
            tasks = json.load(f)
        with open(QUERIES_FILE, 'r', encoding='utf-8') as f:
            original_tasks = json.load(f)
    except FileNotFoundError:
        print(f"Error: {INPUT_FILE} not found.")
        return

    print(f"Starting processing for {len(tasks)} tasks...")

    original_tasks_dict = {}
    for task in original_tasks:
        original_tasks_dict[task.get("id")]= task
    for task in tasks:
        query_id = task.get("id")
        chat_history = task.get("chat_history")
        original_tasks = original_tasks_dict.get(query_id)
        PROMPT = f"""You are an expert AI evaluator. Assess the conversation against its original task.

## Original Task
{original_tasks}

## Chat History
{chat_history}

## Scoring criteria:
- react_score: How well the agent reasons, acts, and adapts based on observations (1-10)
- cot_score: How clearly and logically the agent thinks step-by-step before concluding (1-10)
- task_completion: How fully and accurately the original task was addressed (1-10)
- overall_performance: Holistic quality of the agent's response across all dimensions (1-10)

Return ONLY valid JSON, no other text:

{{
  "task_id": "{query_id}",
  "react_score": <1-10>,
  "cot_score": <1-10>,
  "task_completion": <1-10>,
  "overall_performance": <1-10>
}}"""
        print(f"Processing [{query_id}]")

        # Prepare the payload
        messages = {"role": "user", "content": PROMPT}
        
        try:
            # Send the request
            response = call_ollama(messages)
            response.raise_for_status() # Check for HTTP errors
            
            agent_result = json.loads(response.get("content", "{}"))
            
            # Add the original ID to the response for tracking
            agent_result["task_id"] = query_id
            
            # Save incrementally
            append_to_json(OUTPUT_FILE, agent_result)
            print(f"Successfully saved response for {query_id}")

        except requests.exceptions.RequestException as e:
            print(f"Failed to process {query_id}: {e}")
            continue

    print("\nAll tasks completed.")

if __name__ == "__main__":
    run_agent_tasks()