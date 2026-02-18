from sqlalchemy import Column, Integer, Date, Boolean, ForeignKey, DateTime
from app.core.database import Base

class SalesDay(Base):
    __tablename__ = "sales_days"

    id = Column(Integer, primary_key=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"))
    date = Column(Date)
    is_closed = Column(Boolean, default=False)
    is_deleted = Column(Boolean, default=False, nullable=False)
    deleted_at = Column(DateTime, nullable=True)
    deleted_by = Column(Integer, ForeignKey("users.id"), nullable=True)

