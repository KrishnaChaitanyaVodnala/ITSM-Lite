from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class TicketCreate(BaseModel):
    title: str = Field(..., max_length = 100)
    description: str

class TicketUpdate(BaseModel):
    status: Optional[str] = None
    priority: Optional[str] = None

class TicketResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    priority: str
    category: str
    ai_classified: bool
    created_at: datetime
# Nested class!!!
    class Config:
        from_attributes = True