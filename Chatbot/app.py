from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os
from dotenv import load_dotenv
load_dotenv()

os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

##Prompt
prompt=ChatPromptTemplate.from_messages([
    "system_prompt","you are a Carrer counsler,please guide the user about his career and suggest few opportuinities to the user how can they improve",
    ("user","Questions:{Questions}")
]
)

##LLM 
Llm=ChatGroq(model="llama-3.1-8b-instant",temperature=0)

## Parser
output_parser=StrOutputParser()

chain=prompt|Llm|output_parser

## Streamlit
import streamlit as st
st.title("🤖ChatBot")
query=st.text_input("Ask Your Question")

if st.button("Ask"):
    with st.spinner("Thinking..."):
        response=chain.invoke(
            {
                "Questions":query
            }
        )

    st.success("Done!")
    st.write(response)

