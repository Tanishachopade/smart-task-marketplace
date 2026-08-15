from sqlalchemy.orm import Session

from app.models.worker import Worker
from app.models.worker_skill import WorkerSkill

from app.services.category_service import (
    get_or_create_category
)

from app.services.skill_service import (
    get_or_create_skill
)


def create_worker(
    db: Session,
    name: str,
    skills: list[str],
    category: str,
    rating: float,
    experience: int
):

    # Get or create category
    category_obj = get_or_create_category(
        db=db,
        category_name=category
    )

    # Create worker
    new_worker = Worker(
        name=name,
        category_id=category_obj.id,
        rating=rating,
        experience=experience
    )

    db.add(new_worker)

    db.commit()

    db.refresh(new_worker)

    # Add worker skills
    for skill_name in skills:

        skill_obj = get_or_create_skill(
            db=db,
            skill_name=skill_name
        )

        worker_skill = WorkerSkill(
            worker_id=new_worker.id,
            skill_id=skill_obj.id
        )

        db.add(worker_skill)

    db.commit()

    db.refresh(new_worker)

    return new_worker