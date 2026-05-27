from sqlalchemy.orm import Session
from sqlalchemy import desc, and_
from app.models.models import User, Transaction, Budget, Memory, AILog, TransactionCategory
from app.schemas.schemas import (
    UserCreate, TransactionCreate, BudgetCreate, MemoryCreate
)
from app.core.security import get_password_hash, verify_password
from datetime import datetime, timedelta
from typing import Optional, List
import logging

logger = logging.getLogger(__name__)

class UserService:
    """Service for user operations"""
    
    @staticmethod
    def create_user(db: Session, user: UserCreate) -> User:
        """Create new user"""
        db_user = User(
            email=user.email,
            username=user.username,
            full_name=user.full_name,
            hashed_password=get_password_hash(user.password)
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    
    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[User]:
        """Get user by email"""
        return db.query(User).filter(User.email == email).first()
    
    @staticmethod
    def get_user_by_username(db: Session, username: str) -> Optional[User]:
        """Get user by username"""
        return db.query(User).filter(User.username == username).first()
    
    @staticmethod
    def get_user(db: Session, user_id: int) -> Optional[User]:
        """Get user by ID"""
        return db.query(User).filter(User.id == user_id).first()
    
    @staticmethod
    def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
        """Authenticate user"""
        user = UserService.get_user_by_email(db, email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

class TransactionService:
    """Service for transaction operations"""
    
    @staticmethod
    def create_transaction(
        db: Session,
        user_id: int,
        transaction: TransactionCreate
    ) -> Transaction:
        """Create new transaction"""
        db_transaction = Transaction(
            user_id=user_id,
            amount=transaction.amount,
            category=transaction.category,
            description=transaction.description,
            merchant=transaction.merchant,
            transaction_date=transaction.transaction_date,
            is_recurring=transaction.is_recurring,
            is_subscription=transaction.is_subscription
        )
        db.add(db_transaction)
        db.commit()
        db.refresh(db_transaction)
        return db_transaction
    
    @staticmethod
    def get_user_transactions(
        db: Session,
        user_id: int,
        skip: int = 0,
        limit: int = 100,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        category: Optional[str] = None
    ) -> List[Transaction]:
        """Get user transactions with filtering"""
        query = db.query(Transaction).filter(Transaction.user_id == user_id)
        
        if start_date:
            query = query.filter(Transaction.transaction_date >= start_date)
        if end_date:
            query = query.filter(Transaction.transaction_date <= end_date)
        if category:
            query = query.filter(Transaction.category == category)
        
        return query.order_by(desc(Transaction.transaction_date)).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_monthly_spending(db: Session, user_id: int, month: str) -> float:
        """Get total spending for a month (format: YYYY-MM)"""
        year, month_num = map(int, month.split("-"))
        start_date = datetime(year, month_num, 1)
        
        if month_num == 12:
            end_date = datetime(year + 1, 1, 1)
        else:
            end_date = datetime(year, month_num + 1, 1)
        
        result = db.query(Transaction).filter(
            and_(
                Transaction.user_id == user_id,
                Transaction.transaction_date >= start_date,
                Transaction.transaction_date < end_date
            )
        ).all()
        
        return sum(t.amount for t in result)
    
    @staticmethod
    def get_transaction(db: Session, transaction_id: int, user_id: int) -> Optional[Transaction]:
        """Get transaction by ID"""
        return db.query(Transaction).filter(
            and_(
                Transaction.id == transaction_id,
                Transaction.user_id == user_id
            )
        ).first()
    
    @staticmethod
    def update_transaction(
        db: Session,
        transaction_id: int,
        user_id: int,
        update_data: dict
    ) -> Optional[Transaction]:
        """Update transaction"""
        transaction = TransactionService.get_transaction(db, transaction_id, user_id)
        if not transaction:
            return None
        
        for key, value in update_data.items():
            if value is not None:
                setattr(transaction, key, value)
        
        transaction.updated_at = datetime.now()
        db.commit()
        db.refresh(transaction)
        return transaction
    
    @staticmethod
    def delete_transaction(db: Session, transaction_id: int, user_id: int) -> bool:
        """Delete transaction"""
        transaction = TransactionService.get_transaction(db, transaction_id, user_id)
        if not transaction:
            return False
        
        db.delete(transaction)
        db.commit()
        return True

class BudgetService:
    """Service for budget operations"""
    
    @staticmethod
    def create_budget(db: Session, user_id: int, budget: BudgetCreate) -> Budget:
        """Create new budget"""
        from datetime import datetime
        month = budget.month or datetime.now().strftime("%Y-%m")
        
        db_budget = Budget(
            user_id=user_id,
            category=budget.category,
            monthly_limit=budget.monthly_limit,
            month=month,
            alert_threshold=budget.alert_threshold
        )
        db.add(db_budget)
        db.commit()
        db.refresh(db_budget)
        return db_budget
    
    @staticmethod
    def get_user_budgets(db: Session, user_id: int, month: Optional[str] = None) -> List[Budget]:
        """Get user budgets"""
        query = db.query(Budget).filter(Budget.user_id == user_id)
        
        if month:
            query = query.filter(Budget.month == month)
        
        return query.all()
    
    @staticmethod
    def get_budget(db: Session, budget_id: int, user_id: int) -> Optional[Budget]:
        """Get budget by ID"""
        return db.query(Budget).filter(
            and_(
                Budget.id == budget_id,
                Budget.user_id == user_id
            )
        ).first()
    
    @staticmethod
    def update_budget(db: Session, budget_id: int, user_id: int, update_data: dict) -> Optional[Budget]:
        """Update budget"""
        budget = BudgetService.get_budget(db, budget_id, user_id)
        if not budget:
            return None
        
        for key, value in update_data.items():
            if value is not None:
                setattr(budget, key, value)
        
        budget.updated_at = datetime.now()
        db.commit()
        db.refresh(budget)
        return budget

class MemoryService:
    """Service for financial memory operations"""
    
    @staticmethod
    def create_memory(db: Session, user_id: int, memory: MemoryCreate) -> Memory:
        """Create memory entry"""
        db_memory = Memory(
            user_id=user_id,
            content=memory.content,
            memory_type=memory.memory_type,
            importance_score=memory.importance_score
        )
        db.add(db_memory)
        db.commit()
        db.refresh(db_memory)
        return db_memory
    
    @staticmethod
    def get_user_memories(db: Session, user_id: int) -> List[Memory]:
        """Get user memories"""
        return db.query(Memory).filter(Memory.user_id == user_id).all()

class AILogService:
    """Service for AI operation logging"""
    
    @staticmethod
    def log_action(
        db: Session,
        user_id: int,
        action: str,
        input_data: dict,
        output_data: dict,
        tokens_used: int = 0,
        execution_time: float = 0.0,
        success: bool = True,
        error_message: Optional[str] = None
    ) -> AILog:
        """Log AI agent action"""
        log_entry = AILog(
            user_id=user_id,
            action=action,
            input_data=input_data,
            output_data=output_data,
            tokens_used=tokens_used,
            execution_time=execution_time,
            success=success,
            error_message=error_message
        )
        db.add(log_entry)
        db.commit()
        db.refresh(log_entry)
        return log_entry
