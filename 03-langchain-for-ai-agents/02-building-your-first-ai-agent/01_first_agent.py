# STEP 0: Load environment variables

from pathlib import Path
from dotenv import load_dotenv

script_dir = Path(__file__).resolve().parent
load_dotenv(script_dir.parent.parent / ".env")


# STEP 1: Initialize the model

from langchain.chat_models import init_chat_model

model = init_chat_model("google_genai:gemini-3.5-flash-lite")

print("Model initialized successfully")


# STEP 2: Define tools

from langchain_core.tools import tool
import math


@tool
def add(a: float, b: float) -> float:
    """
    Add two numbers together.
    The agent will use this when it detects an addition problem.
    """
    return a + b


@tool
def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers together.
    Used for multiplication tasks.
    """
    return a * b


@tool
def divide(a: float, b: float) -> str:
    """
    Divide the first number by the second.
    Includes error handling for division by zero.
    """
    if b == 0:
        return "Error: Cannot divide by zero"
    return str(a / b)


@tool
def square_root(number: float) -> str:
    """
    Calculate the square root of a number.
    Includes error handling for negative inputs.
    """
    if number < 0:
        return "Error: Cannot take square root of a negative number"
    return str(math.sqrt(number))


# Combine all tools into a list
tools = [add, multiply, divide, square_root]


# Display available tools
print("=== Available Tools ===")

for t in tools:
    print(f"  • {t.name}: {t.description}")

print()


# STEP 3: Create the Agent

from langchain.agents import create_agent

agent = create_agent(
    model=model,
    tools=tools,
)

print("Agent created successfully")