from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date
from app.models.sale import Sale

def generate_receipt_number(
    db: Session,
    organization_id: int,
    sales_day_date: date
) -> str:
    prefix = sales_day_date.strftime("%Y-%m-%d")

    count_today = db.query(func.count(Sale.id)).filter(
        Sale.organization_id == organization_id,
        Sale.receipt_number.like(f"{prefix}-%")
    ).scalar() or 0

    sequence = count_today + 1
    return f"{prefix}-{sequence:04d}"
