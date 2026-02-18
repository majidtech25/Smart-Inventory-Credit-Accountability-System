from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi.responses import HTMLResponse

from app.core.database import SessionLocal 
from app.api.deps import require_roles
from app.core.dependencies import get_db_with_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/{sale_id}/thermal")
def get_thermal_receipt(
    sale_id: int,
    user=Depends(require_roles("employee", "manager", "employer")),
    db: Session = Depends(get_db_with_user)
):
    from app.services.receipt_builder import build_receipt
    from app.services.thermal_receipt import render_thermal_receipt

    receipt = build_receipt(db, sale_id)
    return render_thermal_receipt(receipt)


@router.get("/{sale_id}/preview", response_class=HTMLResponse)
def get_receipt_preview(
    sale_id: int,
    user=Depends(require_roles("employee", "manager", "employer")),
    db: Session = Depends(get_db_with_user)
):
    from app.services.receipt_builder import build_receipt
    from app.services.receipt_html import render_receipt_html

    receipt = build_receipt(db, sale_id)
    return render_receipt_html(receipt)
