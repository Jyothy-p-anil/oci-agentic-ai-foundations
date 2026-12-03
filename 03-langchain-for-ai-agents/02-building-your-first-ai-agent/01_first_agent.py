# STEP 0: Load environment variables

from pathlib import Path
from dotenv import load_dotenv

script_dir = Path(__file__).resolve().parent
load_dotenv(script_dir.parent.parent / ".env")


# STEP 1: Initialize the model

from langchain.chat_models import init_chat_model

model = init_chat_model("google_genai:gemini-3.5-flash-lite")

print("Model initialized successfully")