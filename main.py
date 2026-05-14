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
from pydantic import BaseModel, Field

load_dotenv()

tavily = TavilyClient()

class Source(BaseModel):
    """Schema for a source used by the agent"""
    url:str = Field(description="The URL of the source")
    
class AgentResponse(BaseModel):
    """Schema for agent response"""
    answer: str = Field(description="The agent's answer to the query")
    sources: list[Source] = Field(description="List of sources used to generate the answers", default_factory=list)
    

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
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)


def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages":[
       HumanMessage(content="What is today's weather like in Bengaluru?"
    )]})
    print(result["structured_response"])

if __name__ == "__main__":
    main()