import json
from sqlalchemy.orm import Session
from app.models.audit_log import AuditLog


def log_action(
    db: Session,
    organization_id: int,
    user_id: int,
    action: str,
    entity_type: str,
    entity_id: int,
    before_state: dict | None = None,
    after_state: dict | None = None,
):
    audit = AuditLog(
        organization_id=organization_id,
        user_id=user_id,
        action=action,
        entity_type=entity_type,
        entity_id=entity_id,
        before_state=json.dumps(before_state) if before_state else None,
        after_state=json.dumps(after_state) if after_state else None,
    )

    db.add(audit)
    db.flush()
