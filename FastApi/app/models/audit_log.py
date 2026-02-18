from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from datetime import datetime
from app.core.database import Base

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True)

    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    action = Column(String, nullable=False)  # e.g. "CREDIT_CLEARED"
    entity_type = Column(String, nullable=False)  # e.g. "Credit"
    entity_id = Column(Integer, nullable=False)

    before_state = Column(Text, nullable=True)
    after_state = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
