# Chatbot with Tools

An exploratory Jupyter notebook showing how to connect search tools to a Groq chat model and build a tool-calling workflow with LangGraph.

## Tools in the notebook

- **Wikipedia**: retrieves a short result for a topic.
- **arXiv**: searches research papers and returns a short result.
- **Tavily Search**: performs web searches using a Tavily API key.
- **Custom `add` function**: demonstrates a simple Python tool, but it is not currently included in the notebook's `tools` list and therefore is not available to the agent.

The notebook also demonstrates a LangGraph state graph, tool-calling loops, and in-memory conversation state using a thread ID.

## Requirements

- Python 3.10 or later
- A Groq API key
- A Tavily API key for web search

## Setup

Open PowerShell in this directory and create/activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the notebook dependencies:

```powershell
python -m pip install jupyter ipykernel langgraph langchain-core langchain-community langchain-groq python-dotenv arxiv wikipedia tavily-python
```

Create a `.env` file in this directory:

```dotenv
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Do not commit real API keys.

## Open the notebook

From this directory, start Jupyter:

```powershell
.\.venv\Scripts\Activate.ps1
python -m jupyter notebook .\app.ipynb
```

Select the `.venv` Python kernel, then run the notebook cells in order. The notebook reads the API keys with `python-dotenv`.

## Current notebook caveat

The graph examples currently use `langgraph.prebuild` and `add_conditional_edge`. If those cells fail with import or attribute errors, update the import to `langgraph.prebuilt` and use the `add_conditional_edges` graph-builder method supported by the installed LangGraph version.
