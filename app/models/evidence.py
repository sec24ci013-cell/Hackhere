from typing import Optional
from datetime import datetime
from beanie import Document, PydanticObjectId
from pydantic import Field

class Evidence(Document):
    case_id: PydanticObjectId
    type: str
    hash: Optional[str] = None
    path: str
    uploaded_by: PydanticObjectId
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "evidence"
