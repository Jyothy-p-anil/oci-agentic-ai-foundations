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

# STEP 4: Run the Agent

def run_agent(question: str):
    """Run the agent and print a clean, beginner-friendly execution trace."""

    print(f"\n🧑 User: {question}")
    print("-" * 60)

    result = agent.invoke({
        "messages": [("user", question)]
    })

    print("🔎 Clean Agent Execution Trace")
    print("-" * 60)

    step = 1

    for msg in result["messages"]:

        # Human message
        if msg.type == "human":
            print(f"{step}. User asked:")
            print(f"   {msg.content}")
            step += 1

        # AI tool call
        elif msg.type == "ai" and getattr(msg, "tool_calls", None):
            for tool_call in msg.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]

                print(f"{step}. Agent decision:")
                print(f"   I need to use the tool: {tool_name}")
                print(f"   Tool input: {tool_args}")
                step += 1

        # Tool result
        elif msg.type == "tool":
            print(f"{step}. Tool observation:")
            print(f"   Tool returned: {msg.content}")
            step += 1

        # Final AI response
        elif msg.type == "ai" and msg.content:
            print(f"{step}. Final answer:")
            print(f"   {msg.text}")
            step += 1

    print("=" * 60)


# TEST CASE 1: Simple addition

run_agent("What is 42 + 58?")



# TEST CASE 2: Medium complexity — multiple steps

run_agent("What is 15 multiplied by 8, then divided by 3?")


# TEST CASE 3: Complex reasoning — planning required

run_agent(
    "I have a rectangle with width 12 and height 7. "
    "What is its area, and what is the square root of that area?"
)


# TEST CASE 4: Edge case — error handling

run_agent("What is 100 divided by 0?")


# Final message

print("Agent demo complete! Next: try 03_search_agent.py")