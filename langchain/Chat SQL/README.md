# 🗄️ Chat with SQL Database (LangChain & Groq)

An intelligent database querying assistant powered by **LangChain SQL Agents**, **Groq (Llama 3)**, and **Streamlit**. Talk to your relational databases (SQLite or MySQL) in plain English and get instant answers with real-time reasoning steps.

---

## 🌟 Features

- **Natural Language to SQL**: Converts user questions into SQL queries, executes them, and returns formatted conversational answers.
- **Dual Database Support**:
  - **SQLite**: Instant offline querying using the built-in `student.db`.
  - **MySQL**: Connect directly to your live MySQL database with host, user, password, and database credentials.
- **Autonomous SQL Agent**: Uses `create_sql_agent` with `SQLDatabaseToolkit` and `ZERO_SHOT_REACT_DESCRIPTION` reasoning.
- **Ultra-fast LLM Inference**: Powered by **Groq** (`Llama3-8b-8192`) with streaming responses.
- **Transparent Thought Process**: Displays the agent's step-by-step SQL queries and thoughts using `StreamlitCallbackHandler`.
- **Chat History**: Keeps conversation context within the Streamlit session with a one-click history clear button.

---

## 🏗️ Architecture

```
User Prompt (Natural Language)
             │
             ▼
   Streamlit Chat Interface
             │
             ▼
LangChain SQL Agent (Zero-Shot ReAct + Groq Llama 3)
   ├── 1. Inspect Database Schema (SQLDatabaseToolkit)
   ├── 2. Formulate SQL Query
   ├── 3. Execute Query on SQLite / MySQL
   └── 4. Synthesize Final Answer
             │
             ▼
StreamlitCallbackHandler (Thought Process Display) ──> Output Answer
```

---

## 📁 Folder Structure

```
Chat SQL/
├── app.py              # Main Streamlit application
├── sqlite.py           # Script to create and populate sample SQLite student.db
├── student.db          # Sample SQLite database
├── requirements.txt    # Python dependencies
└── README.md           # Documentation
```

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.9+
- Groq API Key ([Get one free from Groq Console](https://console.groq.com/))
- (Optional) A running MySQL instance if connecting to MySQL

### 2. Install Dependencies

```bash
cd "langchain/Chat SQL"
pip install -r requirements.txt
```

### 3. Initialize the Sample Database (Optional)

If `student.db` is not present or you want to recreate it:

```bash
python sqlite.py
```

This creates a `STUDENT` table populated with sample student records (Name, Class, Section, Marks).

### 4. Run the Application

```bash
streamlit run app.py
```

### 5. Using the App

1. Enter your **Groq API Key** in the sidebar.
2. Select your database mode:
   - **Use SQLite 3 Database - Student.db** (Ready out-of-the-box).
   - **Connect to your MySQL Database** (Fill in Host, User, Password, Database Name).
3. Type questions in natural language, for example:
   - *"How many students are in the Data Science class?"*
   - *"Who scored the highest marks in section A?"*
   - *"List all students with marks greater than 80."*

---

## ⚙️ Tech Stack & Dependencies

- `langchain` & `langchain-community`
- `langchain-groq` (Llama 3 8B)
- `SQLAlchemy` & `sqlite3`
- `mysql-connector-python`
- `streamlit`
