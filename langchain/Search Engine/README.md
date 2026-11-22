# 🔎 LangChain Search Engine & Research Agent

An autonomous research assistant built with **LangChain Agents**, **Groq (Llama 3)**, and **Streamlit**. It dynamically chooses and queries web tools (DuckDuckGo, Wikipedia, ArXiv) to retrieve up-to-date facts, research papers, and summaries.

---

## 🌟 Features

- **Multi-Tool Autonomous Agent**: Dynamically evaluates user questions and decides which search tool to invoke:
  - 🌐 **DuckDuckGo Search (`DuckDuckGoSearchRun`)**: Real-time web browsing for current events and broad topics.
  - 📚 **Wikipedia (`WikipediaQueryRun`)**: Comprehensive encyclopedic knowledge and historical context.
  - 📄 **ArXiv (`ArxivQueryRun`)**: Scientific and research papers for deep technical queries.
- **ReAct Agent Architecture**: Built using `initialize_agent` with `AgentType.ZERO_SHOT_REACT_DESCRIPTION`.
- **Fast Groq Inference**: High-speed token generation powered by `ChatGroq` (`Llama3-8b-8192`).
- **Interactive Thought Tracing**: Live thought tracking, action logs, and observations via `StreamlitCallbackHandler`.
- **Exploratory Jupyter Notebook**: Includes `tools_agents.ipynb` for experimenting with agent construction and tool wrappers.

---

## 🏗️ Architecture

```
User Query
    │
    ▼
Streamlit Chat UI
    │
    ▼
LangChain ReAct Agent (Groq Llama 3)
    ├── Decision: Which tool is best suited?
    │       ├── DuckDuckGo (Live web search)
    │       ├── Wikipedia (Encyclopedic background)
    │       └── ArXiv (Academic/scientific papers)
    ├── Tool Execution & Observation
    └── Final Answer Synthesis
    │
    ▼
StreamlitCallbackHandler ──> User Response
```

---

## 📁 Folder Structure

```
Search Engine/
├── app.py                # Main Streamlit chat application
├── tools_agents.ipynb    # Jupyter Notebook experimenting with tools & agents
├── requirements.txt      # Python dependencies
└── README.md             # Documentation
```

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.9+
- Groq API Key ([Get one free from Groq Console](https://console.groq.com/))

### 2. Install Dependencies

```bash
cd "langchain/Search Engine"
pip install -r requirements.txt
```

### 3. Run the Application

```bash
streamlit run app.py
```

### 4. Example Queries to Try

- **General Web Search**: *"What are the latest updates on quantum computing this year?"*
- **Encyclopedic Facts**: *"Tell me about the history of Alan Turing and cryptography."*
- **Scientific Research**: *"Summarize recent ArXiv papers discussing Retrieval Augmented Generation (RAG)."*

---

## ⚙️ Tech Stack & Dependencies

- `langchain` & `langchain-community`
- `langchain-groq` (Llama3-8b-8192)
- `duckduckgo-search`
- `wikipedia`
- `arxiv`
- `streamlit`
