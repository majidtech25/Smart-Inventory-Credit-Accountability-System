from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class AuditLogResponse(BaseModel):
    id: int
    organization_id: int
    user_id: int
    action: str
    entity_type: str
    entity_id: int
    before_state: Optional[str]
    after_state: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
