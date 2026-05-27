from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List, Optional
from app.db.database import get_db
from app.core.security import verify_token
from app.models.models import Transaction as TransactionModel
from app.schemas.schemas import (
    Transaction, TransactionCreate, TransactionUpdate, TransactionList,
    ExpenseAnalytics, AnomalyDetectionResult, FinancialInsight
)
from app.services.service import TransactionService, AILogService
from app.agents.workflow import workflow
from app.utils.analytics import finance_analyzer
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/transactions", tags=["Transactions"])

@router.post("", response_model=Transaction, status_code=status.HTTP_201_CREATED)
async def create_transaction(
    transaction: TransactionCreate,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Create new transaction"""
    
    user_id = int(payload.get("sub"))
    
    # Create transaction
    db_transaction = TransactionService.create_transaction(db, user_id, transaction)
    
    # Attempt AI categorization if not already categorized
    if not db_transaction.category or db_transaction.category == "other":
        try:
            categorization = await workflow.categorize_transaction(
                transaction_description=transaction.description or "",
                merchant=transaction.merchant,
                amount=transaction.amount
            )
            
            if categorization.get("success"):
                db_transaction = TransactionService.update_transaction(
                    db,
                    db_transaction.id,
                    user_id,
                    {
                        "category": categorization.get("category"),
                        "ai_categorized": True
                    }
                )
                
                # Log the categorization action
                AILogService.log_action(
                    db,
                    user_id,
                    "categorize",
                    {"transaction_id": db_transaction.id},
                    categorization
                )
        except Exception as e:
            logger.error(f"Error in AI categorization: {str(e)}")
    
    logger.info(f"Transaction created for user {user_id}: ${transaction.amount}")
    
    return db_transaction

@router.get("", response_model=TransactionList)
async def list_transactions(
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    category: Optional[str] = None
):
    """List user transactions"""
    
    user_id = int(payload.get("sub"))
    
    # Parse dates
    start = None
    end = None
    if start_date:
        start = datetime.fromisoformat(start_date)
    if end_date:
        end = datetime.fromisoformat(end_date)
    
    # Get transactions
    transactions = TransactionService.get_user_transactions(
        db, user_id, skip, limit, start, end, category
    )
    
    # Get total count
    total = db.query(TransactionModel).filter(
        TransactionModel.user_id == user_id
    ).count()
    
    return {
        "items": transactions,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }

@router.get("/{transaction_id}", response_model=Transaction)
async def get_transaction(
    transaction_id: int,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Get specific transaction"""
    
    user_id = int(payload.get("sub"))
    
    transaction = TransactionService.get_transaction(db, transaction_id, user_id)
    
    if not transaction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found"
        )
    
    return transaction

@router.put("/{transaction_id}", response_model=Transaction)
async def update_transaction(
    transaction_id: int,
    transaction_update: TransactionUpdate,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Update transaction"""
    
    user_id = int(payload.get("sub"))
    
    update_data = transaction_update.dict(exclude_unset=True)
    updated = TransactionService.update_transaction(db, transaction_id, user_id, update_data)
    
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found"
        )
    
    return updated

@router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_transaction(
    transaction_id: int,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Delete transaction"""
    
    user_id = int(payload.get("sub"))
    
    success = TransactionService.delete_transaction(db, transaction_id, user_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found"
        )

@router.get("/{transaction_id}/anomaly-check", response_model=AnomalyDetectionResult)
async def check_anomaly(
    transaction_id: int,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Check if transaction is anomalous"""
    
    user_id = int(payload.get("sub"))
    
    transaction = TransactionService.get_transaction(db, transaction_id, user_id)
    
    if not transaction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found"
        )
    
    # Get category transactions for statistics
    category_transactions = TransactionService.get_user_transactions(
        db, user_id, category=transaction.category
    )
    
    if len(category_transactions) < 3:
        return {
            "transaction_id": transaction_id,
            "is_anomaly": False,
            "anomaly_score": 0.0,
            "reason": "Insufficient historical data"
        }
    
    # Calculate statistics
    amounts = [t.amount for t in category_transactions]
    avg = sum(amounts) / len(amounts)
    
    import statistics
    std = statistics.stdev(amounts) if len(amounts) > 1 else 0
    
    # Detect anomaly
    result = await workflow.analyze_transaction_anomalies(
        user_id,
        transaction.amount,
        avg,
        std,
        transaction.category
    )
    
    if result.get("success"):
        result["transaction_id"] = transaction_id
    
    return result

@router.get("/analytics/overview", response_model=ExpenseAnalytics)
async def get_expense_analytics(
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db),
    days: int = Query(30, ge=1, le=365)
):
    """Get expense analytics"""
    
    user_id = int(payload.get("sub"))
    
    # Get transactions for period
    from datetime import timedelta
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    transactions = TransactionService.get_user_transactions(
        db, user_id, start_date=start_date, end_date=end_date
    )
    
    if not transactions:
        return {
            "total_spent": 0,
            "average_transaction": 0,
            "transactions_count": 0,
            "by_category": [],
            "anomalies_detected": 0
        }
    
    # Calculate analytics
    total_spent = sum(t.amount for t in transactions)
    avg_transaction = total_spent / len(transactions)
    
    # By category
    category_spending = finance_analyzer.calculate_category_spending(transactions)
    by_category = [
        {
            "category": cat,
            "amount": amount,
            "percentage": (amount / total_spent * 100) if total_spent > 0 else 0,
            "trend": "up"  # Simplified
        }
        for cat, amount in category_spending.items()
    ]
    
    # Anomalies
    anomalies = finance_analyzer.identify_anomalies(transactions)
    
    return {
        "total_spent": total_spent,
        "average_transaction": avg_transaction,
        "transactions_count": len(transactions),
        "by_category": by_category,
        "anomalies_detected": len(anomalies)
    }
