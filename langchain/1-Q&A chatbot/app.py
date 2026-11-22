import streamlit as st
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# LangSmith Tracking
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = os.getenv(
    "LANGCHAIN_PROJECT_NAME", "q-a"
)

# Prompt Template
Prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert assistant. Please answer user queries accurately."),
    ("human", "Question: {question}")
])


# Generate Response
def generate_response(question, llm, temperature, api_key, max_tokens):

    model = ChatGoogleGenerativeAI(
        model=llm,
        api_key=api_key,
        temperature=temperature,
        max_output_tokens=max_tokens
    )

    output_parser = StrOutputParser()

    chain = Prompt | model | output_parser

    answer = chain.invoke({"question": question})

    return answer


# Application Title
st.title("Enhanced Q&A Chatbot with Gemini")

# Sidebar Settings
st.sidebar.title("Settings")

api_key = st.sidebar.text_input(
    "Enter your Google API Key:",
    type="password"
)

# Gemini Model Selection
llm = st.sidebar.selectbox(
    "Select a Gemini Model",
    ["gemini-3.5-flash"]
)

# Response Parameters
temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=1.0,
    value=0.6
)

max_tokens = st.sidebar.slider(
    "Max Tokens",
    min_value=50,
    max_value=300,
    value=130
)

# Main Interface
st.write("Go ahead and ask any question.")

user_input = st.text_input("You:")

if user_input:

    if not api_key:
        st.warning("Please provide your Google API key.")

    else:
        try:
            with st.spinner("Generating response..."):

                response = generate_response(
                    user_input,
                    llm,
                    temperature,
                    api_key,
                    max_tokens
                )

            st.write(response)

        except Exception as e:
            st.error(f"Error: {e}")

else:
    st.write("Please provide the input query.")
