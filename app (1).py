import chainlit as cl
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create model
model = ChatOpenAI(
    model="inclusionai/ring-2.6-1t:free",
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
    openai_api_base="https://openrouter.ai/api/v1",
)

# Store chat history
chat_history = []

@cl.on_chat_start
async def start():
    global chat_history
    chat_history = []

    await cl.Message(
        content="Stateful chatbot started 🚀"
    ).send()

@cl.on_message
async def main(message: cl.Message):

    global chat_history

    # Add user message
    chat_history.append(HumanMessage(content=message.content))

    # Send full history to model
    response = model.invoke(chat_history)

    # Add AI response
    chat_history.append(AIMessage(content=response.content))

    # Return response
    await cl.Message(
        content=response.content
    ).send()