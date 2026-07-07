# agent.py

import json

import tools
from llm import ask


# Map tool names (used by the LLM) to Python functions
FUNCTIONS = {
    "get_time": tools.get_time,
    "open_notepad": tools.open_notepad,
}


def run_agent(user_input: str):
    """
    Runs one complete agent cycle:
    User -> LLM -> Tool -> LLM -> Final Answer
    """

    messages = [
        {
            "role": "user",
            "content": user_input,
        }
    ]

    # First LLM call
    response = ask(messages)

    # If no tool is needed, return the response directly
    if not response.message.tool_calls:
        return response.message.content

    # Process each requested tool
    for tool_call in response.message.tool_calls:

        function_name = tool_call.function.name

        if function_name not in FUNCTIONS:
            return f"Unknown tool: {function_name}"

        function = FUNCTIONS[function_name]

        arguments = tool_call.function.arguments

        # Handle JSON string arguments if needed
        if isinstance(arguments, str):
            arguments = json.loads(arguments)

        # Execute the tool
        result = function(**arguments)

        # Add assistant tool call message
        messages.append(response.message)

        # Add tool result
        messages.append(
            {
                "role": "tool",
                "content": str(result),
            }
        )

    # Ask the model again with the tool result
    final_response = ask(messages)

    return final_response.message.content