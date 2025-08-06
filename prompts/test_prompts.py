
from agents.claude_agent import claude_call

def test_prompt(prompt: str):
    response = claude_call(prompt)
    print("Prompt:", prompt)
    print("Response:", response)
    return response

if __name__ == "__main__":
    test_prompt("List 3 startup ideas for remote developers.")
