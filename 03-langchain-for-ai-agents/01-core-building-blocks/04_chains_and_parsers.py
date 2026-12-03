from pathlib import Path
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
script_dir = Path(__file__).resolve().parent
load_dotenv(script_dir.parent.parent / ".env")

# Initialize model
model = init_chat_model("google_genai:gemini-3.5-flash-lite")

# Define prompt template
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful coding tutor. Keep answers short and clear."),
    ("human", "Explain {concept} with a simple Python example."),
])

# Build chain
chain = chat_template | model | StrOutputParser()

# Execute chain
result = chain.invoke({"concept": "for loops"})

print("=== Chain Output ===")
print(result)
print()