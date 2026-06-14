from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.worker import WorkerCreate

from app.database.dependencies import get_db

from app.services.worker_service import create_worker

from app.models.worker import Worker
from app.models.task import Task

from app.services.recommendation_service import (
    recommend_workers
)

from app.services.assignment_service import (
    assign_task
)


from app.services.completion_service import (
    complete_task
)

router = APIRouter()


@router.post("/workers")
def add_worker(
    worker: WorkerCreate,
    db: Session = Depends(get_db)
):

    return create_worker(
        db=db,
        name=worker.name,
        skills=worker.skills,
        category=worker.category,
        rating=worker.rating,
        experience=worker.experience
    )


@router.get("/workers")
def get_workers(
    db: Session = Depends(get_db)
):

    workers = db.query(Worker).all()

    return workers


@router.get("/recommend/{task_id}")
def recommend(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:

        return {
            "message": "Task not found"
        }

    workers = db.query(
        Worker
    ).all()

    recommended_workers = recommend_workers(
        task,
        workers
    )

    return [
        {
            "id": item["worker"].id,
            "name": item["worker"].name,
            "score": item["score"]
        }
        for item in recommended_workers
    ]


@router.post("/assign/{task_id}")
def assign(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = assign_task(
        db=db,
        task_id=task_id
    )

    if not task:

        return {
            "message": "Task not found"
        }

    return task

@router.post("/complete/{task_id}")
def complete(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = complete_task(
        db=db,
        task_id=task_id
    )

    if not task:

        return {
            "message": "Task not found"
        }

    return task