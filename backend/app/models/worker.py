from sqlalchemy import Column, Integer, String, Float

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

    skills = Column(
        String,
        nullable=False
    )

    category = Column(
        String,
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