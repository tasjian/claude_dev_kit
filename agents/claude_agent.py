
import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def claude_call(prompt: str, model="claude-3-opus-20240229"):
    message = [{"role": "user", "content": prompt}]
    response = client.messages.create(
        model=model,
        max_tokens=1024,
        messages=message
    )
    return response.content[0].text
