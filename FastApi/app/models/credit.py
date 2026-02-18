from sqlalchemy import Column, Integer, Float, Boolean, ForeignKey, DateTime, CheckConstraint
from datetime import datetime
from app.core.database import Base

class Credit(Base):
    __tablename__ = "credits"

    id = Column(Integer, primary_key=True)

    sale_id = Column(Integer, ForeignKey("sales.id"), nullable=False)  # 🔗
    sales_day_id = Column(Integer, ForeignKey("sales_days.id"), nullable=False)
    employee_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    approved_by_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    amount = Column(Float, nullable=False)
    is_cleared = Column(Boolean, default=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    cleared_at = Column(DateTime, nullable=True)
    is_deleted = Column(Boolean, default=False, nullable=False)
    deleted_at = Column(DateTime, nullable=True)
    deleted_by = Column(Integer, ForeignKey("users.id"), nullable=True)

    __table_args__ = (
        CheckConstraint("amount > 0", name="ck_credit_positive"),
        CheckConstraint(
            "(is_cleared = 0) OR (approved_by_id IS NOT NULL)",
            name="ck_credit_clear_requires_approver"
        ),
    )

