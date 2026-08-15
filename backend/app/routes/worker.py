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
from app.schemas.worker import WorkerCreate, WorkerResponse

router = APIRouter()

def format_worker(worker: Worker):

    return {
        "id": worker.id,
        "name": worker.name,
        "category": worker.category.name,
        "skills": [
            worker_skill.skill.name
            for worker_skill in worker.worker_skills
        ],
        "rating": worker.rating,
        "experience": worker.experience
    }

@router.post("/workers", response_model=WorkerResponse)
def add_worker(
    worker: WorkerCreate,
    db: Session = Depends(get_db)
):

    new_worker = create_worker(
        db=db,
        name=worker.name,
        skills=worker.skills,
        category=worker.category,
        rating=worker.rating,
        experience=worker.experience
    )

    return format_worker(new_worker)

@router.get("/workers", response_model=list[WorkerResponse])
def get_workers(
    db: Session = Depends(get_db)
):

    workers = db.query(Worker).all()

    return [
        format_worker(worker)
        for worker in workers
    ]


@router.get("/recommend/{task_id}")
def recommend(
    task_id: int,
    db: Session = Depends(get_db)
):

    # Find the task
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:

        return {
            "message": "Task not found"
        }

    # Get all workers
    workers = db.query(
        Worker
    ).all()

    # Get ranked recommendations
    recommended_workers = recommend_workers(
        task,
        workers
    )

    # Handle case where no workers exist
    if not recommended_workers:

        return {
            "message": "No workers available"
        }

    # Get the highest-ranked worker
    best_worker = recommended_workers[0]["worker"]

    # Save recommendation only
    task.recommended_worker_id = best_worker.id

    # Do NOT assign the worker
    # Do NOT change task status

    db.commit()

    db.refresh(task)

    # Return top recommended workers
    return [
        {
            "id": item["worker"].id,
            "name": item["worker"].name,
            "score": item["score"]
        }
        for item in recommended_workers
    ]

@router.post("/assign/{task_id}/{worker_id}")
def assign(
    task_id: int,
    worker_id: int,
    db: Session = Depends(get_db)
):

    result = assign_task(
        db=db,
        task_id=task_id,
        worker_id=worker_id
    )

    if result is None:
        return {
            "message": "Task not found"
        }

    if result == "TASK_COMPLETED":
        return {
            "message": "Cannot assign a completed task"
        }

    if result == "WORKER_NOT_FOUND":
        return {
            "message": "Worker not found"
        }

    return result


@router.post("/complete/{task_id}")
def complete(
    task_id: int,
    db: Session = Depends(get_db)
):

    result = complete_task(
        db=db,
        task_id=task_id
    )

    if result is None:
        return {
            "message": "Task not found"
        }

    if result == "TASK_NOT_ASSIGNED":
        return {
            "message": "Task must be assigned before completion"
        }

    if result == "TASK_ALREADY_COMPLETED":
        return {
            "message": "Task is already completed"
        }

    return result