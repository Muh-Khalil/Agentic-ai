# 🤖 Enhanced Q&A Chatbot with Google Gemini & LangChain

An interactive conversational Q&A web application powered by **LangChain**, **Google Gemini**, and **Streamlit**, featuring real-time observability and tracing via **LangSmith**.

---

## 🌟 Features

- **Google Gemini Integration**: Uses `ChatGoogleGenerativeAI` to generate responses.
- **LangChain Expression Language (LCEL)**: Modern LCEL chain structure (`Prompt | Model | StrOutputParser`).
- **Interactive Streamlit UI**: User-friendly web interface with responsive input fields and spinners.
- **Configurable Parameters**:
  - Model selection (e.g., `gemini-3.5-flash`)
  - Temperature control slider (creativity vs. determinism)
  - Max token output slider
- **LangSmith Tracing**: Integrated observability for monitoring token usage, latency, and step-by-step chain execution.
- **Secure Key Management**: Enter your Google API key securely in the sidebar or via environment variables (`.env`).

---

## 🏗️ Architecture

```
User Query ──> ChatPromptTemplate ──> Google Gemini (LLM) ──> StrOutputParser ──> Streamlit UI
                     │
                     └───> LangSmith Tracing & Observability
```

---

## 📁 Project Structure

```
1-Q&A chatbot/
├── .env.example        # Environment variable template
├── .gitignore          # Git ignore rules (protects API keys)
├── app.py              # Main Streamlit application
├── requirements.txt    # Python package dependencies
└── README.md           # Documentation
```

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.9+ installed
- Google Gemini API Key ([Get one from Google AI Studio](https://aistudio.google.com/))
- (Optional) LangSmith API Key ([Get one from LangSmith](https://smith.langchain.com/))

### 2. Clone and Setup Environment

```bash
# Clone the repository
git clone <your-repository-url>
cd "1-Q&A chatbot"

# Create a virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Edit `.env` and fill in your keys:

```env
GOOGLE_API_KEY="your_actual_google_api_key"
LANGCHAIN_API_KEY="your_langsmith_api_key"
LANGCHAIN_PROJECT_NAME="q-a"
```

> **Note**: You can also enter the Google API Key directly into the sidebar at runtime.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will launch in your browser at `http://localhost:8501`.

---

## ⚙️ Dependencies

- `langchain`
- `langchain-google-genai`
- `langchain-community`
- `langchain-core`
- `python-dotenv`
- `streamlit`

---

## 🛡️ License

This project is licensed under the MIT License.
