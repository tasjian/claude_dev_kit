
from langchain.chat_models import ChatAnthropic
from langchain.schema import HumanMessage
import os
from dotenv import load_dotenv

load_dotenv()

def langchain_claude_call(prompt: str):
    chat = ChatAnthropic(
        anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
        model="claude-3-opus-20240229"
    )
    return chat([HumanMessage(content=prompt)]).content
