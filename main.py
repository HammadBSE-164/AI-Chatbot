from langchain_openai import ChatOpenAI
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

# Prompt directly in code
prompt = "Translate 'My name is Hammad' into Urdu."

# Get response
response = model.invoke(prompt)

# Print output
print(response.content)