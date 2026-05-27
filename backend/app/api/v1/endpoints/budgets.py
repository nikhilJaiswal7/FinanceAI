from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime
from app.db.database import get_db
from app.core.security import verify_token
from app.schemas.schemas import Budget, BudgetCreate, BudgetUpdate, BudgetList
from app.services.service import BudgetService, TransactionService
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/budgets", tags=["Budgets"])

@router.post("", response_model=Budget, status_code=status.HTTP_201_CREATED)
async def create_budget(
    budget: BudgetCreate,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Create budget for category"""
    
    user_id = int(payload.get("sub"))
    
    db_budget = BudgetService.create_budget(db, user_id, budget)
    
    logger.info(f"Budget created for user {user_id}: {budget.category}")
    
    return db_budget

@router.get("", response_model=BudgetList)
async def list_budgets(
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db),
    month: Optional[str] = None
):
    """List budgets for user"""
    
    user_id = int(payload.get("sub"))
    
    # Use provided month or current month
    if not month:
        month = datetime.now().strftime("%Y-%m")
    
    budgets = BudgetService.get_user_budgets(db, user_id, month)
    
    # Update current spending
    for budget in budgets:
        spending = TransactionService.get_monthly_spending(db, user_id, budget.month)
        budget.current_spent = spending
    
    # Calculate totals
    total_budget = sum(b.monthly_limit for b in budgets)
    total_spent = sum(b.current_spent for b in budgets)
    
    return {
        "items": budgets,
        "total_budget": total_budget,
        "total_spent": total_spent
    }

@router.get("/{budget_id}", response_model=Budget)
async def get_budget(
    budget_id: int,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Get specific budget"""
    
    user_id = int(payload.get("sub"))
    
    budget = BudgetService.get_budget(db, budget_id, user_id)
    
    if not budget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Budget not found"
        )
    
    # Update spending
    spending = TransactionService.get_monthly_spending(db, user_id, budget.month)
    budget.current_spent = spending
    
    return budget

@router.put("/{budget_id}", response_model=Budget)
async def update_budget(
    budget_id: int,
    budget_update: BudgetUpdate,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Update budget"""
    
    user_id = int(payload.get("sub"))
    
    update_data = budget_update.dict(exclude_unset=True)
    updated = BudgetService.update_budget(db, budget_id, user_id, update_data)
    
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Budget not found"
        )
    
    return updated

@router.delete("/{budget_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_budget(
    budget_id: int,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Delete budget"""
    
    user_id = int(payload.get("sub"))
    
    budget = BudgetService.get_budget(db, budget_id, user_id)
    
    if not budget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Budget not found"
        )
    
    db.delete(budget)
    db.commit()

@router.get("/{budget_id}/status")
async def get_budget_status(
    budget_id: int,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Get budget status and alerts"""
    
    user_id = int(payload.get("sub"))
    
    budget = BudgetService.get_budget(db, budget_id, user_id)
    
    if not budget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Budget not found"
        )
    
    spending = TransactionService.get_monthly_spending(db, user_id, budget.month)
    percentage = (spending / budget.monthly_limit * 100) if budget.monthly_limit > 0 else 0
    remaining = max(0, budget.monthly_limit - spending)
    
    # Determine alert level
    if percentage >= 100:
        alert_level = "critical"
        message = "Budget limit exceeded"
    elif percentage >= budget.alert_threshold:
        alert_level = "warning"
        message = f"Approaching budget limit ({percentage:.1f}%)"
    else:
        alert_level = "ok"
        message = "On track with budget"
    
    return {
        "budget_id": budget_id,
        "category": budget.category,
        "limit": budget.monthly_limit,
        "spent": spending,
        "remaining": remaining,
        "percentage_spent": percentage,
        "alert_level": alert_level,
        "message": message
    }
