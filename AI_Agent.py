from langchain_core.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

class CalculatorInput(TypedDict):
    a: float
    b: float

@tool
def calculator_tool(a: float, b: float) -> str:
     """Useful for performing addition."""
     print("Tool has been called")
     return f"The result of adding {a} and {b} is {a + b}."

def main():
    model = ChatGroq(temperature=0.0, model="llama3-8b-8192")
    tools = [calculator_tool]
    agent_executor = create_react_agent(model, tools)
    
    print("Welcome to the Groq Agent!")
    print("You can ask me to count addition, and I will respond with the result.")

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting the Groq Agent. Goodbye!")
            break
        
        print("Assistant: ", end="")
        system_prompt = SystemMessage(
            content=(
             "You are a helpful assistant. "
            "Only call tools when the user asks for mathematical operations. "
            "Do not use any tools unless they are explicitly relevant."))
        for chunk in agent_executor.stream(
            {"messages": [system_prompt, HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                        print(message.content, end="", flush=True)
        
if __name__ == "__main__":
    main()