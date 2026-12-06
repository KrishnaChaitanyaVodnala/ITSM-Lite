from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key = True, index = True)
    title = Column(String(100), nullable = False)
    description = Column(String, nullable = False)
    status = Column(String, default = "open")
    priority = Column(String, default = "low")
    category = Column(String, default = "other")
    ai_classified = Column(Boolean, default = False)
    created_at = Column(DateTime(timezone = True), server_default = func.now())
    updated_at = Column(DateTime(timezone = True), onupdate = func.now())