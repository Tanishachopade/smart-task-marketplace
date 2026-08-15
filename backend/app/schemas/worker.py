from pydantic import BaseModel


class WorkerCreate(BaseModel):

    name: str
    skills: list[str]
    category: str
    rating: float
    experience: int


class WorkerResponse(BaseModel):

    id: int
    name: str
    category: str
    skills: list[str]
    rating: float
    experience: int