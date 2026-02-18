from fastapi import Request, HTTPException
from jose import jwt
from app.core.config import settings
from app.core.database import SessionLocal
from app.models.subscription import Subscription
from datetime import datetime

async def subscription_middleware(request: Request, call_next):
    auth = request.headers.get("Authorization")
    if not auth:
        return await call_next(request)

    token = auth.split(" ")[1]
    payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])

    db = SessionLocal()
    sub = db.query(Subscription).filter(
        Subscription.organization_id == payload["org"],
        Subscription.is_active == True,
        Subscription.expires_at > datetime.utcnow()
    ).first()

    if not sub:
        raise HTTPException(status_code=402, detail="Subscription expired")

    return await call_next(request)
