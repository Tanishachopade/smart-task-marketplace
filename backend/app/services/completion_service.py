from sqlalchemy.orm import Session

from app.models.task import Task


def complete_task(
    db: Session,
    task_id: int
):

    # Find the task
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:
        return None

    # Only assigned tasks can be completed
    if task.status == "Pending":
        return "TASK_NOT_ASSIGNED"

    # Prevent completing an already completed task
    if task.status == "Completed":
        return "TASK_ALREADY_COMPLETED"

    # Complete the task
    task.status = "Completed"

    db.commit()
    db.refresh(task)

    return task