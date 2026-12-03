from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful coding tutor. Keep answers short and clear."),
    ("human", "Explain {concept} with a simple Python example."),
])

messages = chat_template.format_messages(
    concept="list comprehension"
)

print("=== Chat Messages ===")

for msg in messages:
    print(f"  [{msg.type}]: {msg.content[:80]}...")

print()