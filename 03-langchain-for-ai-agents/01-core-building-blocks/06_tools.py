from pathlib import Path
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool

# Load environment variables
script_dir = Path(__file__).resolve().parent
load_dotenv(script_dir.parent.parent / ".env")
# Initialize model
model = init_chat_model("google_genai:gemini-3.5-flash-lite")

# Define BMI calculation tool
@tool
def calculate_bmi(weight_kg: float, height_m: float) -> str:
    """Calculate Body Mass Index (BMI) given weight in kg and height in meters."""
    bmi = weight_kg / (height_m ** 2)

    if bmi < 18.5:
        category = "underweight"
    elif bmi < 25:
        category = "normal weight"
    elif bmi < 30:
        category = "overweight"
    else:
        category = "obese"

    return f"BMI: {bmi:.1f} ({category})"

# Define word count tool
@tool
def get_word_count(text: str) -> int:
    """Count the number of words in a given text string."""
    return len(text.split())

# Display tool information
print("=== Tool Info ===")
print(f"Name: {calculate_bmi.name}")
print(f"Description: {calculate_bmi.description}")
print(f"Args: {calculate_bmi.args}")
print()

# Bind tools to the model
model_with_tools = model.bind_tools([
    calculate_bmi,
    get_word_count
])

# Invoke the model
response = model_with_tools.invoke(
    "What's the BMI for someone who is 70kg and 1.75m tall?"
)

print("=== Tool Call Response ===")
print(f"Tool calls: {response.tool_calls}")