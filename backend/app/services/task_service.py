# Import SQLAlchemy Session class
# Used to perform database operations (CRUD)
from sqlalchemy.orm import Session

# Import Task model
# Represents the tasks table in PostgreSQL
from app.models.task import Task

# Import ML prediction functions
from app.services.prediction_service import (
    predict_category,
    predict_difficulty
)


# Service function responsible for creating a new task
def create_task(

    # Database session provided by get_db()
    db: Session,

    # Title received from the route
    title: str
):

    # Predict category using ML model
    predicted_category = predict_category(
        title
    )

    # Predict difficulty using ML model
    predicted_difficulty = predict_difficulty(
        title
    )

    # Create Task ORM object
    new_task = Task(
        title=title,
        category=predicted_category,
        difficulty=predicted_difficulty
    )

    # Add object to SQLAlchemy session
    db.add(new_task)

    # Save to PostgreSQL
    db.commit()

    # Reload object from database
    db.refresh(new_task)

    # Return saved task
    return new_task