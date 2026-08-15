from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.database.db import Base


class Worker(Base):

    __tablename__ = "workers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String,
        nullable=False
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.id"),
        nullable=False
    )

    rating = Column(
        Float,
        nullable=False
    )

    experience = Column(
        Integer,
        nullable=False
    )

    # Worker belongs to one category
    category = relationship(
        "Category",
        back_populates="workers"
    )

    # Worker has many WorkerSkill relationships
    worker_skills = relationship(
        "WorkerSkill",
        back_populates="worker"
    )

    # Tasks where this worker was recommended
    recommended_tasks = relationship(
        "Task",
        foreign_keys="Task.recommended_worker_id",
        back_populates="recommended_worker"
    )

    # Tasks actually assigned to this worker
    assigned_tasks = relationship(
        "Task",
        foreign_keys="Task.assigned_worker_id",
        back_populates="assigned_worker"
    )