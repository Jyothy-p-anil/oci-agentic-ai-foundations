from langchain_core.prompts import PromptTemplate

# Define a reusable prompt template
prompt = PromptTemplate.from_template(
    "Explain {concept} in simple terms."
)

# Fill the placeholder
formatted_prompt = prompt.invoke(
    {"concept": "AI Agents"}
)

print(formatted_prompt.to_string())