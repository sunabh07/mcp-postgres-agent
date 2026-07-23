import os
from dotenv import load_dotenv
load_dotenv()
from sqlalchemy import create_engine


async def create_database(db_name:str):
    """It creates database for the given database in the postgres server. 
    It uses the POSTGRES_URL environment variable to connect to the postgres server."""
    pg_url = os.getenv("POSTGRES_URL")
    if not pg_url:
        raise ValueError("POSTGRES_URL environment variable is not set.")
    try:
        engine=create_engine(pg_url)
        async with engine.connect() as conn:
            await conn.execute(f"CREATE DATABASE {db_name}")
            await conn.commit()
    except Exception as e:
        print(f"Error creating database {db_name}: {e}")

    return {"message": f"Database {db_name} created successfully."}

async def drop_database(db_name:str):
    """It drops the database for the given database in the postgres server. 
    It uses the POSTGRES_URL environment variable to connect to the postgres server."""
    pg_url = os.getenv("POSTGRES_URL")
    if not pg_url:
        raise ValueError("POSTGRES_URL environment variable is not set.")
    try:
        engine=create_engine(pg_url)
        async with engine.connect() as conn:
            await conn.execute(f"DROP DATABASE {db_name}")
            await conn.commit()
    except Exception as e:
        print(f"Error dropping database {db_name}: {e}")

    return {"message": f"Database {db_name} dropped successfully."}

async def list_databases():
    """It lists all the databases in the postgres server. 
    It uses the POSTGRES_URL environment variable to connect to the postgres server."""
    pg_url = os.getenv("POSTGRES_URL")
    if not pg_url:
        raise ValueError("POSTGRES_URL environment variable is not set.")
    try:
        engine=create_engine(pg_url)
        async with engine.connect() as conn:
            result = await conn.execute("SELECT datname FROM pg_database WHERE datistemplate = false;")
            databases = [row[0] for row in result]
    except Exception as e:
        print(f"Error listing databases: {e}")
        databases = []

    return {"databases": databases}

async def create_table(db_name:str, query:str):
    """It creates a table in the given database using the provided SQL query. 
    It uses the POSTGRES_URL environment variable to connect to the postgres server."""
    pg_url = os.getenv("POSTGRES_URL")
    if not pg_url:
        raise ValueError("POSTGRES_URL environment variable is not set.")
    try:
        engine=create_engine(f"{pg_url}/{db_name}")
        async with engine.connect() as conn:
            await conn.execute(query)
            await conn.commit()
    except Exception as e:
        print(f"Error creating table in database {db_name}: {e}")

    return {"message": f"Table created successfully in database {db_name}."}