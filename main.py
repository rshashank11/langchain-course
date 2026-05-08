from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import OpenAI
from langchain_tavily import TavilySearch
from tavily import TavilyClient

load_dotenv()

tavily = TavilyClient()

@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    
    return tavily.search(query)
    
llm = ChatOpenAI()
tools = [TavilySearch(), search]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages":[
       HumanMessage(content="What is today's weather like in Bengaluru?"
    )]})
    print(result["messages"][-1].content)

if __name__ == "__main__":
    main()