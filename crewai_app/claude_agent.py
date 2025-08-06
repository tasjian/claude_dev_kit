
# Simulate a CrewAI-style agent loop using Claude

from agents.claude_agent import claude_call

def run_crewai_loop(task: str, tools=None):
    print("[CrewAI Claude Agent] Running task...")
    context = f"Tools available: {', '.join(tools) if tools else 'none'}"
    prompt = f"You are an agent. Task: {task}\nContext: {context}"
    return claude_call(prompt)
