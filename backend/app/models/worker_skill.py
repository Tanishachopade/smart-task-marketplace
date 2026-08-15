from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship

from app.database.db import Base


class WorkerSkill(Base):

    __tablename__ = "worker_skills"

    worker_id = Column(
        Integer,
        ForeignKey("workers.id"),
        primary_key=True
    )

    skill_id = Column(
        Integer,
        ForeignKey("skills.id"),
        primary_key=True
    )

    worker = relationship(
        "Worker",
        back_populates="worker_skills"
    )

    skill = relationship(
        "Skill",
        back_populates="worker_skills"
    )