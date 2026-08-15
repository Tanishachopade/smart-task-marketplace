from sqlalchemy.orm import Session

from app.models.task import Task
from app.models.worker import Worker


def assign_task(
    db: Session,
    task_id: int,
    worker_id: int
):

    # Find the task
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:
        return None

    # Prevent assigning a completed task
    if task.status == "Completed":
        return "TASK_COMPLETED"

    # Check whether the selected worker exists
    worker = db.query(Worker).filter(
        Worker.id == worker_id
    ).first()

    if not worker:
        return "WORKER_NOT_FOUND"

    # Assign the selected worker
    task.assigned_worker_id = worker.id

    # Update task status
    task.status = "Assigned"

    db.commit()
    db.refresh(task)

    return task