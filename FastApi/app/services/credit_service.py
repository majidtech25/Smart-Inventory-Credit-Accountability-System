from datetime import datetime
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.services.audit_service import log_action


def create_credit(db: Session, sales_day_id: int, employee_id: int, amount: float):
    from app.models.credit import Credit
    from app.models.sales_day import SalesDay


    sales_day = db.query(SalesDay).filter_by(id=sales_day_id).first()

    if not sales_day or sales_day.is_closed:
        raise HTTPException(
            status_code=400,
            detail="Cannot assign credit to a closed or invalid sales day"
        )

    credit = Credit(
        sales_day_id=sales_day_id,
        employee_id=employee_id,
        amount=amount
    )

    log_action(
    db,
    organization_id=credit.organization_id,
    user_id=credit.employee_id,
    action="CREATE_CREDIT",
    entity_type="CREDIT",
    entity_id=credit.id,
    after_state={
        "amount": credit.amount,
        "sales_day_id": credit.sales_day_id,
    }
)


    db.add(credit)
    db.commit()
    db.refresh(credit)
    return credit


def clear_credit(db: Session, credit_id: int, approver_id: int):
    credit = db.query(Credit).filter_by(id=credit_id).first()

    before_state = {
    "is_cleared": credit.is_cleared,
    # "approved_by_id": credit.approved_by_id,
}

credit.is_cleared = True
credit.approved_by_id = approver_id

after_state = {
    "is_cleared": True ,
    "cleared_at": str(credit.cleared_at)
    
}

log_action(
    db=db,
    organization_id=credit.organization_id,
    user_id=manager_id,
    action="CREDIT_CLEARED",
    entity_type="Credit",
    entity_id=credit.id,
    before_state=before_state,
    after_state=after_state,
)

    if not credit or credit.is_cleared:
        raise HTTPException(status_code=404, detail="Credit not found or already cleared")

    credit.is_cleared = True
    credit.cleared_at = datetime.utcnow()
    credit.approved_by_id = approver_id

    db.commit()
    return credit


def has_uncleared_credit(db: Session, sales_day_id: int) -> bool:
    return db.query(Credit).filter_by(
        sales_day_id=sales_day_id,
        is_cleared=False
    ).count() > 0
