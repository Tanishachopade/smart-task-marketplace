# Import APIRouter for creating route groups
# Import Depends for dependency injection
from fastapi import APIRouter, Depends

# Import SQLAlchemy Session
# Used for CRUD operations on the database
from sqlalchemy.orm import Session

# Import schema used for validating incoming task data
from app.schemas.task import TaskCreate

# Import Task model representing the tasks table
from app.models.task import Task

# Import database dependency
# Provides a Session and automatically closes it
from app.database.dependencies import get_db

from app.services.task_service import create_task as create_task_service
from app.schemas.task import TaskCreate, TaskResponse
# Create a router object for task-related endpoints
router = APIRouter()


# Test endpoint to verify routing is working
# URL: GET /test
@router.get("/test")
def test_route():

    # Return a simple JSON response
    return {
        "message": "Task routes working"
    }


# Create Task Endpoint
# URL: POST /tasks
@router.post("/tasks", response_model=TaskResponse)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db)
):

    return create_task_service(
        db=db,
        title=task.title
    )


@router.get("/tasks", response_model=list[TaskResponse])
def get_tasks(
    db: Session = Depends(get_db)
):

    tasks = db.query(Task).all()

    return tasks



@router.get("/tasks")
def get_tasks(
    db: Session = Depends(get_db)
):

    tasks = db.query(Task).all()

    return tasks