from fastapi import FastAPI
from app.api import auth, sales
from app.middleware.subscription import subscription_middleware
from app.api import closing
from app.api import receipt
from app.api import audit

app = FastAPI(title="Inventory SaaS API")

# 🔐 Subscription enforcement
@app.middleware("http")
async def enforce_subscription(request, call_next):
    # Allow auth & public endpoints
    if request.url.path.startswith("/auth") or request.url.path == "/":
        return await call_next(request)

    return await subscription_middleware(request, call_next)

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(sales.router, prefix="/sales", tags=["Sales"])
app.include_router(closing.router, prefix="/closing", tags=["Closing"])
app.include_router(receipt.router, prefix="/receipt", tags=["Receipt"])
app.include_router(audit.router)

@app.get("/")
def health():
    return {"status": "ok"}
