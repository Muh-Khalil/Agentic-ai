# 📝 Text & Video Summarizer (YouTube & Web URLs)

An intelligent content summarization web application powered by **LangChain Document Loaders**, **Summarization Chains**, **Groq (Gemma 7B)**, and **Streamlit**.

---

## 🌟 Features

- **Multi-Source Ingestion**:
  - 🎥 **YouTube Videos**: Extracts transcripts using `YoutubeLoader` (via `youtube_transcript_api`).
  - 🌐 **Web Articles & Blogs**: Extracts page text using `UnstructuredURLLoader` with custom headers and SSL handling.
- **Automated URL Validation**: Validates web and video links using `validators`.
- **Customizable Summarization Chain**: Implements LangChain's `load_summarize_chain` (`stuff` chain type) with a custom `PromptTemplate`.
- **Fast Groq LLM Inference**: Powered by `ChatGroq` using the `Gemma-7b-It` model.
- **Clean Streamlit UI**: Input URL, enter your Groq API key, and generate summaries with a single click.

---

## 🏗️ Architecture

```
URL (YouTube or Website)
           │
           ▼
URL Validator (validators.url)
           │
           ▼
Document Loader:
├── If YouTube: YoutubeLoader.from_youtube_url()
└── If Web: UnstructuredURLLoader()
           │
           ▼
Extracted Documents
           │
           ▼
LangChain Summarize Chain (Stuff Type + Custom PromptTemplate)
           │
           ▼
Groq LLM (Gemma-7b-It)
           │
           ▼
300-word Formatted Summary (Streamlit UI)
```

---

## 📁 Folder Structure

```
Text-Summarization/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md           # Documentation
```

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.9+
- Groq API Key ([Get one free from Groq Console](https://console.groq.com/))

### 2. Install Dependencies

```bash
cd "langchain/Text-Summarization"
pip install -r requirements.txt
```

### 3. Run the Application

```bash
streamlit run app.py
```

### 4. How to Use

1. Paste your **Groq API Key** in the sidebar.
2. Enter any public **YouTube video URL** (must have captions/transcripts enabled) or **article / blog post URL**.
3. Click **"Summarize the Content from YT or Website"**.
4. Read your concise 300-word summary.

---

## ⚙️ Tech Stack & Dependencies

- `langchain` & `langchain-community`
- `langchain-groq` (Gemma-7b-It)
- `youtube_transcript_api` & `pytube`
- `unstructured`
- `validators`
- `streamlit`
