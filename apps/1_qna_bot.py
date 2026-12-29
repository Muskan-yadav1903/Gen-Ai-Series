# it use Python, langchain, streamlit and Google Gemini API to create a QnA bot.


# we use dotenv to load environment variables from a .env file into the environment. 
from dotenv import load_dotenv
load_dotenv()
from langchain_openai import ChatOpenAI

# from langchain_google_genai import ChatGoogleGenerativeAI
# streamlit is an library for Python and it provides built-in functions like icons,messages,etc and it supports chatbot,database 
import streamlit as st

llm = ChatOpenAI(model="gpt-6-astra")

st.title("AskBuddy - AI QnA Bot")
st.markdown("My QnA bot with LangChain and Google Gemini!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

query = st.chat_input("Ask anything ?")
if query:
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("user").markdown(query)
    res = llm.invoke(query)
    st.chat_message("ai").markdown(res.content)
    st.session_state.messages.append({"role": "ai", "content": res.content})
