from sqlalchemy.orm import Session

from app.models.task import Task
from app.models.worker import Worker

from app.services.recommendation_service import (
    recommend_workers
)


def assign_task(
    db: Session,
    task_id: int
):

    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:

        return None

    workers = db.query(
        Worker
    ).all()

    recommended_workers = recommend_workers(
        task,
        workers
    )

    best_worker = recommended_workers[0]["worker"]

    task.recommended_worker_id = best_worker.id

    task.assigned_worker_id = best_worker.id

    task.status = "Assigned"

    db.commit()

    db.refresh(task)

    return task