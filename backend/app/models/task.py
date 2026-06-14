# Import column types used to define database table fields
from sqlalchemy import Column, Integer, String

# Import the Base class created in db.py
# All database models inherit from this Base
from app.database.db import Base


# Task model
# This class represents the "tasks" table in PostgreSQL
class Task(Base):

    # Name of the table that will be created in PostgreSQL
    __tablename__ = "tasks"

    # Primary Key
    # Unique identifier for every task
    # Example: 1, 2, 3, 4...
    # index=True makes searching by id faster
    id = Column(Integer, primary_key=True, index=True)

    # Task title entered by the user
    # Example:
    # "Build a React Portfolio Website"
    # nullable=False means this field cannot be empty
    title = Column(String, nullable=False)

    # Category predicted by the ML model
    # Examples:
    # coding, design, writing, data, marketing
    category = Column(String)

    # Difficulty predicted by the ML model
    # Examples:
    # easy, medium, hard
    difficulty = Column(String)

    # ID of the worker recommended by the system
    # Example:
    # 12, 25, 37
    recommended_worker_id = Column(Integer)

    assigned_worker_id = Column(
    Integer,
    nullable=True
)

    status = Column(
    String,
    default="Pending"
)