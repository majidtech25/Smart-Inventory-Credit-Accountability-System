from datetime import date
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.sales_day import SalesDay
from app.services.credit_service import has_uncleared_credit

def open_sales_day(db: Session, org_id: int):
    today = date.today()
    existing = db.query(SalesDay).filter_by(
        organization_id=org_id,
        date=today
    ).first()

    if existing:
        return existing

    day = SalesDay(
        organization_id=org_id,
        date=today
    )
    db.add(day)
    db.commit()
    db.refresh(day)
    return day

def close_sales_day(db, sales_day_id: int):
    from app.models.sales_day import SalesDay
    from app.services.credit_service import has_uncleared_credit
    from app.services.audit_service import log_action

    sales_day = db.query(SalesDay).filter_by(id=sales_day_id).first()
    if not sales_day:
        raise HTTPException(status_code=404, detail="Sales day not found")

    if has_uncleared_credit(db, sales_day_id):
        raise HTTPException(
            status_code=400,
            detail="Cannot close day with outstanding credit"
        )

    log_action(
    db=db,
    organization_id=sales_day.organization_id,
    user_id=manager_id,
    action="SALES_DAY_CLOSED",
    entity_type="SalesDay",
    entity_id=sales_day.id,
    # before_state={"is_closed": False},
    after_state={
        "date": str(sales_day.date),
        "is_closed": True

    },
)
    

    sales_day.is_closed = True
    db.commit()
    return {"status": "closed", "sales_day_id": sales_day_id}
