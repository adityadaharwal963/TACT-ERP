# Setup Instructions

## 1. Create Conda Environment
Create and activate a new conda environment for the project:

```bash
conda create -n rag_agent python=3.11 -y
conda activate rag_agent
```

## 2. Install Requirements
Install the required dependencies using pip:

```bash
pip install -r requirements.txt
```

## 3. Run the Project
Start the application server:

```bash
python main.py
```
*(Optionally, you might need to run `uvicorn main:app --port 9000` or similar depending on the framework used in `main.py`)*

## 4. API Usage Example

### Request
```bash
curl -X POST http://localhost:9000/agent \
  -H "Content-Type: application/json" \
  -d '{"query": "list all files in the current directory"}'
```

### Expected Response
```json
{
  "selected_tools": ["filesystem_list", "filesystem_read"],
  "tool_calls": [
    {
      "tool": "filesystem_list",
      "arguments": {"path": "."},
      "result": ["file1.txt", "file2.py"]
    }
  ],
  "final_answer": "The current directory contains: file1.txt, file2.py"
}
```
