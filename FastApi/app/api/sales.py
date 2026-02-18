from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.api.deps import require_roles
# from app.services.sales_service import create_sale
from app.core.dependencies import get_db_with_user



router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/create")
def create_sale_endpoint(
    sales_day_id: int,
    paid_amount: float,
    items: list[dict],
    user=Depends(require_roles("employee")),
    db: Session = Depends(get_db_with_user)
):
    from app.services.sales_service import create_sale
    return create_sale(
        db=db,
        organization_id=user["org"],
        employee_id=user["sub"],
        sales_day_id=sales_day_id,
        items=items,
        paid_amount=paid_amount
    )
