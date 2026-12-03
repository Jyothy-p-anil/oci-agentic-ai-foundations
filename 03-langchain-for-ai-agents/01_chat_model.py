import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# Load API key
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("API Key Missing")

print("API Key Found")

# Initialize the chat model
model = init_chat_model(
    "gemini-3.5-flash-lite",
    model_provider="google_genai"
)

# Invoke the model
response = model.invoke("What is LangChain?")

# Extract the text response
print(response.text)