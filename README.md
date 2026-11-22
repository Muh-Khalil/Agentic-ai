# 🚀 Generative AI & Agentic AI with LangChain & LangGraph

A modular repository featuring hands-on **Generative AI** applications, **Agentic Workflows**, and **State Machine Orchestrations** built using **LangChain**, **LangGraph**, and modern LLMs (Google Gemini, Groq / Llama 3 / Gemma).

---

## 🏗️ Repository Architecture

The repository is structured into two core tracks:

```
Generative AI/
├── langchain/                       # Track 1: Chains, Toolkits & Interactive Web Agents
│   ├── 1-Q&A chatbot/               # Conversational Q&A with Gemini, LCEL & LangSmith
│   ├── Chat SQL/                    # SQL Database Agent (SQLite & MySQL)
│   ├── Search Engine/               # Autonomous Research Agent (DuckDuckGo, Wikipedia, ArXiv)
│   ├── Text-Summarization/          # Video & Web URL Summarizer
│   └── README.md                    # LangChain track overview
│
├── Langgraph/                       # Track 2: Cyclic Graphs & Stateful Agent Workflows
│   ├── Basic-workflow/              # StateGraph fundamentals, nodes, edges & transitions
│   └── README.md                    # LangGraph track overview
│
├── .gitignore                       # Global git ignore rules (protects API keys & venv)
├── requirements.txt                 # Root Python dependencies
└── README.md                        # Main repository documentation
```

---

## 📂 Project Tracks & Highlights

### 🦜 1. [LangChain Applications (`langchain/`)](./langchain)

Practical applications demonstrating LLM chains, tool integrations, and interactive Streamlit interfaces:

| Project | Description | Models & Tools |
|---|---|---|
| **[1-Q&A chatbot](./langchain/1-Q&A%20chatbot)** | Interactive conversational Q&A assistant with runtime parameter controls (temperature, tokens) and LangSmith tracing. | Google Gemini, LCEL, LangSmith, Streamlit |
| **[Chat SQL](./langchain/Chat%20SQL)** | Talk to relational databases in plain English. Generates and executes SQL queries on SQLite and MySQL. | Groq (Llama 3), SQLDatabaseToolkit, Streamlit |
| **[Search Engine](./langchain/Search%20Engine)** | Autonomous ReAct agent dynamically invoking search tools to answer queries with live web data. | Groq (Llama 3), DuckDuckGo, Wikipedia, ArXiv |
| **[Text-Summarization](./langchain/Text-Summarization)** | Ingests and summarizes long-form content from YouTube videos and website articles. | Groq (Gemma 7B), YouTubeLoader, UnstructuredURLLoader |

---

### 🕸️ 2. [LangGraph Workflows (`Langgraph/`)](./Langgraph)

Stateful, cyclical, and multi-actor agent orchestration:

| Project | Description | Core Concepts |
|---|---|---|
| **[Basic-workflow](./Langgraph/Basic-workflow)** | Step-by-step introduction to LangGraph state machines: State schemas, node functions, edge routing, compilation, and execution. | `StateGraph`, `TypedDict`, `START`/`END` edges, Compilation |

---

## 🛠️ Tech Stack & Ecosystem

- **Frameworks**: [LangChain](https://www.langchain.com/) | [LangGraph](https://langchain-ai.github.io/langgraph/)
- **LLM Providers**: Google Gemini (`ChatGoogleGenerativeAI`) | Groq (`ChatGroq` - Llama 3 8B, Gemma 7B)
- **Observability**: [LangSmith](https://smith.langchain.com/) for tracing and evaluation
- **Web UI**: [Streamlit](https://streamlit.io/)
- **Data & Tools**: SQLite, MySQL, DuckDuckGo Search, Wikipedia API, ArXiv API, YouTube Transcript API

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd "Generative AI"
```

### 2. Set Up Virtual Environment
```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# macOS / Linux:
source venv/bin/activate
```

### 3. Install Dependencies
You can install dependencies for a specific project:
```bash
# Example: Q&A Chatbot
cd "langchain/1-Q&A chatbot"
pip install -r requirements.txt
```

Or for LangGraph workflows:
```bash
pip install langgraph typing-extensions ipykernel
```

### 4. Configure API Keys
For applications requiring API keys, set up your keys via `.env` or input them directly into the Streamlit sidebar:
- **Google Gemini API Key**: [Google AI Studio](https://aistudio.google.com/)
- **Groq API Key**: [Groq Console](https://console.groq.com/)
- **LangSmith API Key**: [LangSmith Dashboard](https://smith.langchain.com/)

---

## 🛡️ Security Best Practices

- All private API keys and `.env` files are excluded from git via [`.gitignore`](file:///d:/Dev/Generative%20AI/.gitignore).
- Never commit `.env` files containing live credentials. Use `.env.example` as a template.

---

## 📄 License

This repository is licensed under the MIT License.
