# Import create_engine, which creates the connection bridge
# between our FastAPI application and PostgreSQL
from sqlalchemy import create_engine

# Import tools for creating database sessions and models
from sqlalchemy.orm import sessionmaker, declarative_base

# Import DATABASE_URL from config.py
# This value comes from the .env file
from app.core.config import DATABASE_URL


# Create the SQLAlchemy Engine
# Think of this as the main connection manager
# that knows how to communicate with PostgreSQL
engine = create_engine(DATABASE_URL)


# Create a Session Factory
# Whenever we want to interact with the database,
# we'll create a session from this factory
SessionLocal = sessionmaker(

    # Changes are not automatically committed
    # We must explicitly call db.commit()
    autocommit=False,

    # Changes are not automatically pushed to the database
    # before queries are executed
    autoflush=False,

    # Attach this session factory to our Engine
    bind=engine
)


# Create the Base class for all database models
# Later:
#
# class User(Base):
#     ...
#
# class Task(Base):
#     ...
#
# SQLAlchemy uses this Base class to convert
# Python classes into PostgreSQL tables
Base = declarative_base()