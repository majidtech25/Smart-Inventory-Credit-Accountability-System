from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.models.audit_log import AuditLog
from datetime import datetime


def get_audit_logs(
    db: Session,
    *,
    organization_id: int,
    user_id: int | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    action: str | None = None,
    entity_type: str | None = None,
    skip: int = 0,
    limit: int = 50,
):
    query = db.query(AuditLog).filter(
        AuditLog.organization_id == organization_id
    )

    if user_id:
        query = query.filter(AuditLog.user_id == user_id)

    if start_date:
        query = query.filter(AuditLog.created_at >= start_date)

    if end_date:
        query = query.filter(AuditLog.created_at <= end_date)

    if action:
        query = query.filter(AuditLog.action == action)

    if entity_type:
        query = query.filter(AuditLog.entity_type == entity_type)

    return query.order_by(AuditLog.created_at.desc()).offset(skip).limit(limit).all()
