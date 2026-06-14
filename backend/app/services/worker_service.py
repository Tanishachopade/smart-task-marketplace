from sqlalchemy.orm import Session

from app.models.worker import Worker

def create_worker(
    db: Session,
    name: str,
    skills: str,
    category: str,
    rating: float,
    experience: int
):

    new_worker = Worker(
    name=name,
    skills=skills,
    category=category,
    rating=rating,
    experience=experience
)

    db.add(new_worker)

    db.commit()

    db.refresh(new_worker)

    return new_worker