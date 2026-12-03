from langchain_core.prompts import PromptTemplate

simple_template = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} to a complete beginner in 2-3 sentences."
)

formatted = simple_template.format(topic="AI agents")

print("=== Formatted Prompt ===")
print(formatted)
print()