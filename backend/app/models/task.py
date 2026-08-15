from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database.db import Base


class Task(Base):

    __tablename__ = "tasks"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(
        String,
        nullable=False
    )

    # Task belongs to one category
    category_id = Column(
        Integer,
        ForeignKey("categories.id"),
        nullable=False
    )

    # Predicted difficulty
    difficulty = Column(
        String,
        nullable=False
    )

    # Current task status
    status = Column(
        String,
        nullable=False,
        default="Pending"
    )

    # Worker recommended by the system
    recommended_worker_id = Column(
        Integer,
        ForeignKey("workers.id"),
        nullable=True
    )

    # Worker actually assigned to the task
    assigned_worker_id = Column(
        Integer,
        ForeignKey("workers.id"),
        nullable=True
    )

    # Category relationship
    category = relationship(
        "Category",
        back_populates="tasks"
    )

    # Recommended worker relationship
    recommended_worker = relationship(
        "Worker",
        foreign_keys=[recommended_worker_id],
        back_populates="recommended_tasks"
    )

    # Assigned worker relationship
    assigned_worker = relationship(
        "Worker",
        foreign_keys=[assigned_worker_id],
        back_populates="assigned_tasks"
    )