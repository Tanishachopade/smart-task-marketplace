from pydantic import BaseModel


class WorkerCreate(BaseModel):

    name: str

    skills: str

    category: str

    rating: float

    experience: int