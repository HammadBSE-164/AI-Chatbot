import chainlit as cl
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

# Load .env variables
load_dotenv()

# Create model
model = ChatOpenAI(
    model="inclusionai/ring-2.6-1t:free",
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
    openai_api_base="https://openrouter.ai/api/v1",
)

# Handle messages
@cl.on_message
async def main(message: cl.Message):

    response = model.invoke(message.content)

    await cl.Message(
        content=response.content
    ).send()