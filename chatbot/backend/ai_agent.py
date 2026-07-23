import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv  
from mcp_agent import MCPAgent
load_dotenv() 

agent=MCPAgent()

llm=ChatOpenAI(
    model_name="gpt-4o",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.4
)


