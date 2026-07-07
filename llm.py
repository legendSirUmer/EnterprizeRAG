from ollama import chat
from tool_registry import TOOLS

def ask(messages):
    return chat(
        model="gemma4:e4b",
        messages=messages,
        tools=TOOLS,
    )