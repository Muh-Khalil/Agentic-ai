# Chatbot with MCP Tools

A LangChain agent that discovers and uses tools from two Model Context Protocol (MCP) servers:

- **Math server** (`mathserver.py`, stdio): `add(a, b)` and `subtract(a, b)`.
- **Weather server** (`weatherserver.py`, Streamable HTTP): `get_weather(location)`.

The client uses Groq's Qwen model. The weather tool is currently a demo stub: it returns a fixed response and does not look up live weather.

## Requirements

- Python 3.10 or later
- A Groq API key

## Setup

Open PowerShell in this directory and create/activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install langgraph langchain langchain-groq langchain-mcp-adapters==0.3.2 "mcp>=1.24,<2" python-dotenv
```

The MCP version range is intentional: `langchain-mcp-adapters` 0.3.2 is incompatible with MCP 2.x.

Create a `.env` file in this directory containing your key:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Do not commit a real API key.

## Run

Start the weather server in one PowerShell window:

```powershell
.\.venv\Scripts\Activate.ps1
python .\weatherserver.py
```

It serves the Streamable HTTP MCP endpoint at `http://localhost:8000/mcp`. Leave this process running.

In a second PowerShell window, from this same directory, run the chatbot:

```powershell
.\.venv\Scripts\Activate.ps1
python .\client.py
```

The client starts the math server automatically over stdio, discovers tools from both servers, and sends a sample arithmetic request to the agent.

## Project files

| File | Purpose |
|---|---|
| `client.py` | Connects to the MCP servers, loads the Groq model, and runs the agent. |
| `mathserver.py` | Exposes addition and subtraction tools over stdio. |
| `weatherserver.py` | Exposes the demo weather tool over Streamable HTTP. |
