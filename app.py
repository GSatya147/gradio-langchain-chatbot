from langchain_groq import ChatGroq
import gradio as gr

import os

def chatbot(message, history):
    llm = ChatGroq(
        model=os.getenv("MODEL"),
        temperature=0
    )

    response = llm.invoke({message})
    return response

gr.ChatInterface(
    fn=chatbot
).launch()