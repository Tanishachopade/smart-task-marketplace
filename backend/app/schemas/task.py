from pydantic import BaseModel, Field


class TaskCreate(BaseModel):

    title: str = Field(
        min_length=3
    )

class TaskResponse(BaseModel):
    id: int
    title: str
    category_id: int
    difficulty: str
    status: str
    recommended_worker_id: int | None
    assigned_worker_id: int | None
    
    class Config:
        from_attributes = True    