from fastapi import APIRouter
from app.api.v1.endpoints import auth, transactions, budgets, chat

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(transactions.router)
api_router.include_router(budgets.router)
api_router.include_router(chat.router)

@api_router.get("/", tags=["API"])
async def api_root():
    """API root endpoint"""
    return {
        "message": "AI Finance Agent API v1",
        "endpoints": {
            "auth": "/auth",
            "transactions": "/transactions",
            "budgets": "/budgets",
            "chat": "/chat"
        }
    }
