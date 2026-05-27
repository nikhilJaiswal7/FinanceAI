from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.core.security import verify_token
from app.schemas.schemas import ChatRequest, ChatResponse
from app.services.service import AILogService
from app.agents.workflow import workflow
import time
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat", tags=["Chat & AI"])

@router.post("/message", response_model=ChatResponse)
async def chat_message(
    request: ChatRequest,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Send message to AI finance assistant"""
    
    user_id = int(payload.get("sub"))
    
    start_time = time.time()
    
    try:
        # Process through workflow
        result = await workflow.process_user_query(
            user_id=user_id,
            message=request.message,
            context={
                "conversation_history": [
                    {"role": m.role, "content": m.content}
                    for m in request.conversation_history or []
                ]
            },
            db=db
        )
        
        execution_time = time.time() - start_time
        
        if not result.get("success"):
            # Log failed action
            AILogService.log_action(
                db,
                user_id,
                "answer_question",
                {"message": request.message},
                {},
                execution_time=execution_time,
                success=False,
                error_message=result.get("error")
            )
            
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=result.get("error", "Failed to process query")
            )
        
        # Log successful action
        AILogService.log_action(
            db,
            user_id,
            "answer_question",
            {"message": request.message},
            {"response": result.get("response")},
            execution_time=execution_time,
            success=True
        )
        
        logger.info(f"Chat message processed for user {user_id}")
        
        return {
            "response": result.get("response", "I encountered an error processing your request."),
            "insights": [],
            "suggested_actions": [],
            "confidence": 0.8
        }
    
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        
        execution_time = time.time() - start_time
        AILogService.log_action(
            db,
            user_id,
            "answer_question",
            {"message": request.message},
            {},
            execution_time=execution_time,
            success=False,
            error_message=str(e)
        )
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error processing your message"
        )

@router.get("/suggestions")
async def get_suggestions(
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Get AI suggestions for user"""
    
    user_id = int(payload.get("sub"))
    
    # In production, generate personalized suggestions based on user data
    suggestions = [
        {
            "title": "Budget Alert",
            "description": "You're approaching your food budget limit",
            "severity": "warning",
            "action": "Review your food expenses"
        },
        {
            "title": "Subscription Leak",
            "description": "Found 2 unused subscriptions costing $25/month",
            "severity": "info",
            "action": "Cancel unused services"
        },
        {
            "title": "Savings Opportunity",
            "description": "Switching insurance providers could save 15%",
            "severity": "info",
            "action": "Compare insurance quotes"
        }
    ]
    
    return {"suggestions": suggestions}

@router.post("/insights")
async def generate_insights(
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Generate financial insights"""
    
    user_id = int(payload.get("sub"))
    
    # In production, generate insights based on user's financial data
    insights = [
        {
            "title": "Spending Increase",
            "description": "Your food spending increased 20% this month",
            "severity": "warning",
            "recommendation": "Track your meals more carefully",
            "metric_value": 20.0
        },
        {
            "title": "Positive Trend",
            "description": "You're saving $200 more than last month",
            "severity": "info",
            "recommendation": "Keep up the good work!",
            "metric_value": 200.0
        }
    ]
    
    return {"insights": insights}
