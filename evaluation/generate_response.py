import json
import requests
import os
import dotenv

dotenv.load_dotenv()

# --- Configuration ---
API_URL = os.getenv("API_URL","http://localhost:9000/agent")
LEVEL = os.getenv("LEVEL")
INPUT_FILE = f"evaluation_data/level{LEVEL}_queries.json"
OUTPUT_FILE = f"response/base/level{LEVEL}_response.json"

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
        print(INPUT_FILE)
        with open(INPUT_FILE, 'r', encoding='utf-8') as f:
            tasks = json.load(f)
    except FileNotFoundError:
        print(f"Error: {INPUT_FILE} not found.")
        return

    print(f"Starting processing for {len(tasks)} tasks...")

    for task in tasks:
        query_id = task.get("id")
        query_text = task.get("query")
        
        print(f"Processing [{query_id}]: {query_text}")

        # Prepare the payload
        payload = {"query": query_text}
        
        try:
            # Send the request
            response = requests.post(API_URL, json=payload)
            response.raise_for_status() # Check for HTTP errors
            
            agent_result = response.json()
            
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