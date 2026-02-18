from sqlalchemy import (
    Column, Integer, Float, DateTime, ForeignKey, String, CheckConstraint, Index, Boolean
)
from datetime import datetime
from app.core.database import Base




class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True)

    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    sales_day_id = Column(Integer, ForeignKey("sales_days.id"), nullable=False)
    employee_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    receipt_number = Column(String, unique=True, index=True, nullable=False)

    total_amount = Column(Float, nullable=False)
    paid_amount = Column(Float, nullable=False)
    credit_amount = Column(Float, nullable=False)
    is_deleted = Column(Boolean, default=False, nullable=False)
    deleted_at = Column(DateTime, nullable=True)
    deleted_by = Column(Integer, ForeignKey("users.id"), nullable=True)


    created_at = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        CheckConstraint("paid_amount >= 0", name="ck_paid_non_negative"),
        CheckConstraint("credit_amount >= 0", name="ck_credit_non_negative"),
        CheckConstraint(
            "paid_amount + credit_amount = total_amount",
            name="ck_payment_balance"
        ),
        Index("ix_sales_sales_day", sales_day_id),
        Index("ix_sales_employee", employee_id), 
    )
    
