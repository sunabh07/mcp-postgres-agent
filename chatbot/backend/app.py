from fastapi import FastAPI
from contextlib import asynccontextmanager
from mcp_agent import MCPAgent



app=FastAPI()


agent=MCPAgent()

@asynccontextmanager
async def lifespan(_:FastAPI):
    await agent.connect()
    yield
    await agent.close()



@app.post("/chat")
async def chat(query:str):

    
    return {"message": "Hello from the chatbot!"}