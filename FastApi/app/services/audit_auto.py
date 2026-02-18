import json
from sqlalchemy import inspect
from app.models.audit_log import AuditLog

def model_to_dict(obj):
    return {
        c.key: getattr(obj, c.key)
        for c in inspect(obj).mapper.column_attrs
    }

def get_changed_fields(obj):
    state = inspect(obj)
    changes = {}

    for attr in state.attrs:
        hist = attr.history
        if not hist.has_changes():
            continue

        changes[attr.key] = {
            "before": hist.deleted[0] if hist.deleted else None,
            "after": hist.added[0] if hist.added else None
        }

    return changes

def auto_log(db, instance, action, user_id, organization_id):
    entity_type = instance.__class__.__name__.upper()
    entity_id = getattr(instance, "id", None)

    before = None
    after = None

    if action == "CREATE":
        after = model_to_dict(instance)

    elif action == "UPDATE":
        before = get_changed_fields(instance)
        after = model_to_dict(instance)

    elif action == "DELETE":
        before = model_to_dict(instance)

    log = AuditLog(
        organization_id=organization_id,
        user_id=user_id,
        action=action,
        entity_type=entity_type,
        entity_id=entity_id,
        before_state=json.dumps(before) if before else None,
        after_state=json.dumps(after) if after else None,
    )

    db.add(log)
