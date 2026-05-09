from datetime import datetime
from beanie import Document
from pydantic import Field

class Case(Document):
    title: str
    crime_type: str
    status: str = "open"
    risk_score: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "cases"
