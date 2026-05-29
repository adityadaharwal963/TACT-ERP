
## Run
 
```bash
pip install -r requirements.txt
uvicorn main:app --port 9000
```
 
```bash
curl -X POST http://localhost:9000/agent \
  -H "Content-Type: application/json" \
  -d '{"query": "list all files in the current directory"}'
```
