import asyncio
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from connector import tools

llm = ChatOllama(model="qwen3.5:4b", temperature=0)

agent = create_agent(
    llm,
    tools,
    system_prompt="""
    You are a travel planning agent.
    You can search destinations, estimate budgets, and propose itineraries.
    Use tools when needed.
    """,
)

def run_travel_agent(user_request: str) -> str:
    result = asyncio.run(
        agent.ainvoke({"messages": [{"role": "user", "content": user_request}]})
    )
    return result["messages"][-1].content