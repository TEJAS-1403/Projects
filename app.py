from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages(
    [
        #rules for the Chat bot
        ("system", "You are a helpful AI bot. please respond to the asked questions."),
        ("user", "{input_text}")
    ]
)

# Streamlit framework
st.title("This is my first chat bot using Ollama and Gemma2:2b")
input_text = st.text_input("Ask question to my GPT")

#ollama model integration
llm = Ollama(model="gemma2:2b")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"input_text": input_text}))