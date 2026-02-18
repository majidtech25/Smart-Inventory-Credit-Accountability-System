from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db 
from app.core.dependencies import get_current_user
from app.models.audit_log import AuditLog
from app.schemas.audit import AuditLogResponse
from app.core.dependencies import get_db_with_user

router = APIRouter(prefix="/audit", tags=["Audit"])


@router.get("/", response_model=List[AuditLogResponse])
def get_audit_logs(
    employee_id: Optional[int] = Query(None),
    db: Session = Depends(get_db_with_user),
    current_user=Depends(get_current_user),
):
    query = db.query(AuditLog).filter(
        AuditLog.organization_id == current_user.organization_id
    )

    if employee_id:
        query = query.filter(AuditLog.user_id == employee_id)

    return query.order_by(AuditLog.created_at.desc()).all()
