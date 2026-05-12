import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
import gradio as gr


load_dotenv()


def chatbot(message, history):

    message_dict: list[dict] = [{"role": "user", "content": message}]
    history += message_dict

    llm = ChatGroq(model=os.getenv("MODEL"), temperature=0)

    response = llm.invoke(history)
    return response.content


gr.ChatInterface(fn=chatbot).launch()
