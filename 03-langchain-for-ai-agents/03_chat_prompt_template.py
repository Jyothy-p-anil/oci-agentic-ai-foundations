from langchain_core.prompts import ChatPromptTemplate

# Define a chat prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful Python tutor."),
    ("human", "Explain {concept} with a simple Python example.")
])

# Fill the placeholder
formatted_prompt = prompt.invoke(
    {"concept": "for loops"}
)

print(formatted_prompt.to_string())