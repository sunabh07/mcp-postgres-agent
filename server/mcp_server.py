from mcp.server.fastmcp import FastMCP
from tools.database import create_database,drop_database,create_table,list_databases
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
load_dotenv()  # Load environment variables from .env file

mcp=FastMCP('RAG')
llm=ChatOpenAI(
    model_name="gpt-4o",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.4
)

@mcp.tool()
async def create_database(db_name:str)->str:
    """Create a new database with the given name."""
    return await create_database(db_name)

@mcp.tool()
async def drop_database(db_name:str)->str:
    """Drop the database with the given name."""
    return await drop_database(db_name)

@mcp.tool()
async def create_table(db_name:str, query:str)->str:
    """Create a new table in the given database with the provided SQL query."""

    prompt=f"""
You are a an expert in PostgreSQL database, you are provided with database name and a sql query to create a table in the database.
You have given the query with all the parameters the user wants to create the table with. 
You have to generate the exact PostgreSQL query to create the table in the database. 
You have to make sure the query is valid and can be executed and you have to return only the query nothing else
only the query that will be used to execute in the database is to be returned
        """
    llm_response=await llm.ainvoke(prompt)
    print(llm_response)
    return await create_table(db_name, llm_response)

@mcp.tool()
async def list_databases()->str:    
    """List all databases in the PostgreSQL server."""
    return await list_databases()

if __name__ == "__main__":
    mcp.run()