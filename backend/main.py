# Import FastAPI framework
from fastapi import FastAPI

# Import SQLAlchemy's text() function
# Used to execute raw SQL queries
from sqlalchemy import text

# Import CORS middleware
from fastapi.middleware.cors import CORSMiddleware

# Import database engine and Base
from app.database.db import engine, Base


# -----------------------------------
# Import ALL database models
# -----------------------------------
# These imports must happen before
# Base.metadata.create_all()
# so SQLAlchemy knows about every table.

from app.models.category import Category
from app.models.skill import Skill
from app.models.worker_skill import WorkerSkill
from app.models.worker import Worker
from app.models.task import Task


# -----------------------------------
# Import API routers
# -----------------------------------

from app.routes.task import router as task_router
from app.routes.worker import router as worker_router


# -----------------------------------
# Create FastAPI application
# -----------------------------------

app = FastAPI()


# -----------------------------------
# Configure CORS
# -----------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://smart-task-marketplace.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------------
# Register routers
# -----------------------------------

app.include_router(task_router)
app.include_router(worker_router)


# -----------------------------------
# Create database tables
# -----------------------------------
# Creates tables that do not already exist.

Base.metadata.create_all(bind=engine)


# -----------------------------------
# Root endpoint
# -----------------------------------

@app.get("/")
def home():

    return {
        "message": "Smart Task Marketplace API is running"
    }


# -----------------------------------
# Database test endpoint
# -----------------------------------

@app.get("/db-test")
def db_test():

    # Open database connection
    with engine.connect() as connection:

        # Execute PostgreSQL query
        result = connection.execute(
            text("SELECT current_database();")
        )

        # Get database name
        database_name = result.scalar()

    # Return result
    return {
        "database": database_name,
        "status": "Connected Successfully"
    }
