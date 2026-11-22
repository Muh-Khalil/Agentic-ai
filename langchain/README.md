# 🦜 LangChain Applications Suite

This directory contains practical Generative AI and Agentic applications built with **LangChain**, exploring different LLM architectures, chains, agents, and toolkits.

---

## 📂 Subprojects Overview

| Project | Description | Models & Tools |
|---|---|---|
| **[1-Q&A chatbot](./1-Q&A%20chatbot)** | Enhanced Q&A chatbot with temperature and token controls, LCEL chain design, and real-time observability. | Google Gemini, LangSmith, Streamlit |
| **[Chat SQL](./Chat%20SQL)** | Natural language database query assistant interacting with SQLite and MySQL databases. | Groq (Llama 3), SQLDatabaseToolkit, Streamlit |
| **[Search Engine](./Search%20Engine)** | Autonomous ReAct research agent searching across web, encyclopedic, and academic sources. | Groq (Llama 3), DuckDuckGo, Wikipedia, ArXiv |
| **[Text-Summarization](./Text-Summarization)** | Document & media summarizer ingesting YouTube video transcripts and web articles. | Groq (Gemma 7B), YouTubeLoader, UnstructuredURLLoader |

---

## 🧠 Key LangChain Concepts Explored

1. **LangChain Expression Language (LCEL)**:
   - Declarative composition of chains using `Prompt | Model | StrOutputParser`.
   - Used in `1-Q&A chatbot`.

2. **Autonomous Tool-Using Agents**:
   - Zero-shot ReAct (`Reasoning + Acting`) agent loops.
   - Dynamic tool selection and handling parsing errors.
   - Used in `Search Engine` and `Chat SQL`.

3. **Database Toolkits & Schemas**:
   - Inspecting schema metadata and generating secure SQL queries with `SQLDatabaseToolkit`.
   - Used in `Chat SQL`.

4. **Document Loaders & Summarization Chains**:
   - Ingesting transcripts and raw web HTML via `YoutubeLoader` and `UnstructuredURLLoader`.
   - Executing `stuff` summarization chains with custom prompt constraints.
   - Used in `Text-Summarization`.

5. **Observability & Callbacks**:
   - Deep step-by-step tracing with **LangSmith**.
   - Real-time agent thought streaming with `StreamlitCallbackHandler`.

---

## 🚀 Getting Started

Navigate to any subproject folder and follow its dedicated `README.md`:

```bash
# Example: Running the Q&A Chatbot
cd "1-Q&A chatbot"
pip install -r requirements.txt
streamlit run app.py
```
