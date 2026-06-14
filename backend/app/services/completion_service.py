from sqlalchemy.orm import Session

from app.models.task import Task


def complete_task(
    db: Session,
    task_id: int
):

    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:

        return None

    task.status = "Completed"

    db.commit()

    db.refresh(task)

    return task