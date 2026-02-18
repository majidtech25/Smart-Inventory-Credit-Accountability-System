from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.api.deps import require_roles
from app.services.closing_report_service import generate_daily_closing_report
from app.core.dependencies import get_db_with_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/daily-report/{sales_day_id}")
def daily_closing_report(
    sales_day_id: int,
    user=Depends(require_roles("manager", "employer")),
    db: Session = Depends(get_db_with_user)
):
    return generate_daily_closing_report(db, sales_day_id)
