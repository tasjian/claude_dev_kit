
from agents.tools import calculator_tool

TOOLS = {
    "calculator_tool": calculator_tool
}

def call_tool(tool_name: str, input_str: str):
    tool = TOOLS.get(tool_name)
    if not tool:
        return f"Tool '{tool_name}' not found."
    return tool(input_str)
