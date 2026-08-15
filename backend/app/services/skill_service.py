from sqlalchemy.orm import Session

from app.models.skill import Skill


def get_or_create_skill(
    db: Session,
    skill_name: str
):

    skill = db.query(Skill).filter(
        Skill.name == skill_name
    ).first()

    if not skill:

        skill = Skill(
            name=skill_name
        )

        db.add(skill)

        db.commit()

        db.refresh(skill)

    return skill