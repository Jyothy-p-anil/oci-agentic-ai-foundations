from pathlib import Path
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage

# Load environment variables
script_dir = Path(__file__).resolve().parent
load_dotenv(script_dir.parent.parent / ".env")

# Initialize model
model = init_chat_model("google_genai:gemini-3.5-flash-lite")

# Create an in-memory conversation store
memory = InMemoryChatMessageHistory()

# Seed conversation history
memory.add_message(HumanMessage(
    content="My name is Alex and I'm learning LangChain"
))

memory.add_message(AIMessage(
    content="Nice to meet you, Alex! LangChain is a great choice."
))

memory.add_message(HumanMessage(
    content="What tools should I learn first?"
))

memory.add_message(AIMessage(
    content="Start with PromptTemplates and simple chains, then move to tools and agents."
))

# Display stored messages
print("=== Memory Contents ===")

for msg in memory.messages:
    print(f"  [{msg.type}]: {msg.content[:80]}...")

print()

# Create a prompt with conversation history
chat_with_memory = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful tutor. Use the conversation history to personalize your responses."),
    ("placeholder", "{history}"),
    ("human", "{question}"),
])

# Build chain
chain_with_memory = chat_with_memory | model | StrOutputParser()

# Pass conversation history and new question
result = chain_with_memory.invoke({
    "history": memory.messages,
    "question": "What was my name again?"
})

print("=== Memory-Aware Response ===")
print(result)
print()