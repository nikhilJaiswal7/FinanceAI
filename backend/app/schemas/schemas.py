from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum

class TransactionCategoryEnum(str, Enum):
    FOOD = "food"
    TRANSPORT = "transport"
    UTILITIES = "utilities"
    ENTERTAINMENT = "entertainment"
    SHOPPING = "shopping"
    HEALTH = "health"
    EDUCATION = "education"
    HOUSING = "housing"
    SUBSCRIPTIONS = "subscriptions"
    INVESTMENTS = "investments"
    SAVINGS = "savings"
    INSURANCE = "insurance"
    OTHER = "other"

# ========================
# User Schemas
# ========================

class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None

class User(UserBase):
    id: int
    is_active: bool
    is_verified: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: User

# ========================
# Transaction Schemas
# ========================

class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0)
    category: Optional[TransactionCategoryEnum] = TransactionCategoryEnum.OTHER
    description: Optional[str] = None
    merchant: Optional[str] = None
    transaction_date: datetime
    is_recurring: bool = False
    is_subscription: bool = False

class TransactionCreate(TransactionBase):
    pass

class TransactionUpdate(BaseModel):
    amount: Optional[float] = None
    category: Optional[TransactionCategoryEnum] = None
    description: Optional[str] = None
    merchant: Optional[str] = None
    is_recurring: Optional[bool] = None
    is_subscription: Optional[bool] = None

class Transaction(TransactionBase):
    id: int
    user_id: int
    is_anomaly: bool
    anomaly_score: float
    ai_categorized: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class TransactionList(BaseModel):
    items: List[Transaction]
    total: int
    page: int
    page_size: int

# ========================
# Budget Schemas
# ========================

class BudgetBase(BaseModel):
    category: str
    monthly_limit: float = Field(..., gt=0)
    alert_threshold: float = Field(default=80.0, ge=0, le=100)

class BudgetCreate(BudgetBase):
    month: Optional[str] = None  # Format: YYYY-MM

class BudgetUpdate(BaseModel):
    monthly_limit: Optional[float] = None
    alert_threshold: Optional[float] = None
    is_active: Optional[bool] = None

class Budget(BudgetBase):
    id: int
    user_id: int
    current_spent: float
    month: str
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class BudgetList(BaseModel):
    items: List[Budget]
    total_budget: float
    total_spent: float

# ========================
# Memory Schemas
# ========================

class MemoryBase(BaseModel):
    content: str
    memory_type: Optional[str] = None
    importance_score: float = Field(default=0.5, ge=0.0, le=1.0)

class MemoryCreate(MemoryBase):
    pass

class Memory(MemoryBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# ========================
# AI Log Schemas
# ========================

class AILogBase(BaseModel):
    action: str
    model_used: str = "gpt-4"
    success: bool = True

class AILog(AILogBase):
    id: int
    user_id: int
    input_data: Optional[dict] = None
    output_data: Optional[dict] = None
    tokens_used: int
    execution_time: float
    created_at: datetime

    class Config:
        from_attributes = True

# ========================
# Prediction & Analytics
# ========================

class CategorySpending(BaseModel):
    category: str
    amount: float
    percentage: float
    trend: str  # "up", "down", "stable"

class ExpenseAnalytics(BaseModel):
    total_spent: float
    average_transaction: float
    transactions_count: int
    by_category: List[CategorySpending]
    anomalies_detected: int

class PredictionResult(BaseModel):
    predicted_amount: float
    confidence: float
    trend: str
    recommendation: str

class AnomalyDetectionResult(BaseModel):
    transaction_id: int
    is_anomaly: bool
    anomaly_score: float
    reason: str

class FinancialInsight(BaseModel):
    title: str
    description: str
    severity: str  # "info", "warning", "critical"
    recommendation: str
    metric_value: Optional[float] = None

class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime

class ChatRequest(BaseModel):
    message: str
    conversation_history: Optional[List[ChatMessage]] = None

class ChatResponse(BaseModel):
    response: str
    insights: List[FinancialInsight]
    suggested_actions: List[str]
    confidence: float

# ========================
# Error Responses
# ========================

class ErrorResponse(BaseModel):
    detail: str
    error_code: str
    timestamp: datetime

    class Config:
        from_attributes = True
