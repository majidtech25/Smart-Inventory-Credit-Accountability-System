from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi import HTTPException

def generate_daily_closing_report(db: Session, sales_day_id: int):
    from app.models.sale import Sale
    from app.models.credit import Credit
    from app.models.sales_day import SalesDay
    from app.models.user import User

    sales_day = db.query(SalesDay).filter_by(id=sales_day_id).first()
    if not sales_day:
        raise HTTPException(status_code=404, detail="Sales day not found")

    # --- Aggregates ---
    totals = db.query(
        func.coalesce(func.sum(Sale.total_amount), 0),
        func.coalesce(func.sum(Sale.paid_amount), 0),
        func.coalesce(func.sum(Sale.credit_amount), 0),
    ).filter(Sale.sales_day_id == sales_day_id).one()

    total_sales, expected_cash, total_credit = totals

    outstanding_credit = db.query(
        func.coalesce(func.sum(Credit.amount), 0)
    ).filter(
        Credit.sales_day_id == sales_day_id,
        Credit.is_cleared == False
    ).scalar()

    # --- Per-employee breakdown ---
    per_employee = db.query(
        User.id.label("employee_id"),
        User.email.label("employee"),
        func.coalesce(func.sum(Sale.total_amount), 0).label("total_sales"),
        func.coalesce(func.sum(Sale.paid_amount), 0).label("cash_collected"),
        func.coalesce(func.sum(Sale.credit_amount), 0).label("credit_issued"),
    ).join(
        Sale, Sale.employee_id == User.id
    ).filter(
        Sale.sales_day_id == sales_day_id
    ).group_by(User.id).all()

    # --- Closure rule ---
    can_close = outstanding_credit == 0

    return {
        "sales_day_id": sales_day_id,
        "date": sales_day.date,
        "is_closed": sales_day.is_closed,

        "totals": {
            "total_sales": float(total_sales),
            "expected_cash": float(expected_cash),
            "total_credit": float(total_credit),
            "outstanding_credit": float(outstanding_credit),
        },

        "per_employee": [
            {
                "employee_id": row.employee_id,
                "employee": row.employee,
                "total_sales": float(row.total_sales),
                "cash_collected": float(row.cash_collected),
                "credit_issued": float(row.credit_issued),
            }
            for row in per_employee
        ],

        "can_close": can_close
    }
