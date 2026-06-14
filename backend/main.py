# Import FastAPI framework
from fastapi import FastAPI

# Import SQLAlchemy's text() function
# Used to execute raw SQL queries
from sqlalchemy import text

# Import the Engine object we created in db.py
# The Engine knows how to connect to PostgreSQL
from app.database.db import engine


# Import Base from db.py
# Base stores metadata about all database models
# SQLAlchemy uses it to create tables
from app.database.db import Base

# Import Task model so SQLAlchemy knows it exists
from app.models.task import Task

from app.models.worker import Worker

from app.routes.task import router as task_router

from app.routes.worker import router as worker_router

from fastapi.middleware.cors import CORSMiddleware


# Create the FastAPI application
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(task_router)
app.include_router(worker_router)
Base.metadata.create_all(bind=engine)

# Root endpoint
# URL: http://127.0.0.1:8000/
@app.get("/")
def home():

    # Return a JSON response
    return {
        "message": "Smart Task Marketplace API is running"
    }


# Database test endpoint
# URL: http://127.0.0.1:8000/db-test
@app.get("/db-test")
def db_test():

    # Create a database connection using the Engine
    # The connection automatically closes when the block ends
    with engine.connect() as connection:

        # Execute a PostgreSQL query
        # current_database() returns the name of the connected database
        result = connection.execute(
            text("SELECT current_database();")
        )

        # Extract the single value returned by the query
        # Example:
        # smart_task_marketplace
        database_name = result.scalar()

    # Return the database name as JSON
    return {
        "database": database_name,
        "status": "Connected Successfully"
    }

    