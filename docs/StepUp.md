# Execution & Evaluation Guide

Follow these steps to run the agent system and execute evaluations.

## Prerequisites & Infrastructure Setup

Before running the agent or evaluation scripts, ensure the local services (Ollama and PostgreSQL database) are running.

### 1. Start Ollama Service
Ensure the Ollama server is running locally so the models are accessible:
```bash
ollama serve
```
*(Alternatively, launch the Ollama desktop application on macOS.)*

### 2. Start the Backend Infrastructure
Run the PostgreSQL database and MCP server services using Docker Compose from the `sandbox` directory:
```bash
cd sandbox
docker compose up -d
```

---

## Running the Agent

With the infrastructure active, you can now launch the agent.

### 3. Navigate to the Agent Directory
Go to the directory of the specific agent you wish to run (e.g., `rag_agent`):
```bash
cd agents/rag_agent
```

### 4. Activate the Conda Environment
Activate the environment configured for the agent:
```bash
conda activate rag_agent
```

### 5. Start the Agent Server
Run the agent script to start the agent service (which typically runs on port `9000`):
```bash
python main.py
```

---

## Running Evaluation

Once the agent service is up and running, you can execute the evaluation suite.

### 6. Open a New Terminal and Go to Evaluation
Open a new terminal session and navigate to the `evaluation` directory:
```bash
cd evaluation
```

### 7. Configure Environment Variables
Update the `.env` file in the `evaluation` directory with the desired model and level. For example:
```ini
MODEL=gemma4:e4b
EVALUATOR_MODEL=gemma4:31b
Level=2
API_URL="http://localhost:9000/agent"
```

### 8. Run the Evaluation Script
Execute the script to generate and evaluate agent responses:
```bash
python generate_response.py
```
