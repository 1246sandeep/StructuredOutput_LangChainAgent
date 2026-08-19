from typing import List
from  pydantic import BaseModel , Field

from dotenv import load_dotenv
import sys

from langchain.agents import  create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

load_dotenv()
sys.stdout.reconfigure(encoding='utf-8')

class Source(BaseModel):
    """Schema for a source used by the agent """
    url:str = Field(description="The url of the sourcec ")

class AgentResponse(BaseModel):
    """Schema for a agent responce with answer and sourcecs"""
    answer:str = Field(description="The Agent's answer to the query")
    Sources:List[Source] = Field(default_factory= list , description="List of source used to generate the answers")



llm =ChatOpenAI(model="gpt-5")
tools =[TavilySearch()]
agent = create_agent(model=llm,tools=tools,response_format=AgentResponse)



def main():
    print("hello from Course")
    result = agent.invoke({"messages":HumanMessage(content="Search for 3 job opening for ai engineers using langchain in hyderabad india on lnkedin and list their details")})
    safe_result = str(result).encode("ascii", "ignore").decode()
    print(safe_result)
   

if __name__ == "__main__":
    main()
 