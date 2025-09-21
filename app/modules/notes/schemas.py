from typing import Optional
from pydantic import BaseModel, Field, ConfigDict

class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    content: str = Field(..., min_length=1)

class NoteUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=120)
    content: Optional[str] = Field(None, min_length=1)

class NoteOut(BaseModel):
    id: int
    title: str
    content: str
    model_config = ConfigDict(from_attributes=True)

# Todo preguntar para que podría servir esto
__all__ = ["NoteCreate", "NoteUpdate", "NoteOut"]

