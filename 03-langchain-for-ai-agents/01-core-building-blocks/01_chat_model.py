import os
from pathlib import Path
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

script_dir = Path(__file__).resolve().parent
env_path = script_dir.parent.parent / ".env"

load_dotenv(dotenv_path=env_path)

print("GOOGLE_API_KEY found:", bool(os.getenv("GOOGLE_API_KEY")))

model = init_chat_model("google_genai:gemini-3.5-flash-lite")

response = model.invoke("What is LangChain in one sentence?")

print("=== Model Response ===")
print(response.text)
print()