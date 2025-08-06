
from langchain.chat_models import ChatAnthropic
from langchain.agents import initialize_agent, Tool
from langchain.memory import ConversationBufferMemory
from agents.tools import calculator_tool
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatAnthropic(
    anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
    model="claude-3-opus-20240229"
)

tools = [
    Tool(
        name="Calculator",
        func=calculator_tool,
        description="Performs basic arithmetic from string input"
    )
]

memory = ConversationBufferMemory(memory_key="chat_history")

agent_chain = initialize_agent(
    tools, llm, agent="chat-conversational-react-description", memory=memory, verbose=True
)

def run_langchain_agent(prompt: str):
    return agent_chain.run(prompt)
