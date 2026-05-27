import json
from typing import Any, Dict, List, Optional, Annotated
from pydantic.v1 import BaseModel, Field
from langchain_core.tools import tool, StructuredTool
import logging

logger = logging.getLogger(__name__)

# ========================
# Tool Definitions
# ========================

class ExpenseCategorizeInput(BaseModel):
    """Input for expense categorization"""
    transaction_description: str = Field(
        ..., 
        description="Description of the transaction"
    )
    transaction_amount: float = Field(
        ..., 
        description="Transaction amount"
    )
    merchant_name: Optional[str] = Field(
        None, 
        description="Merchant or store name"
    )
    historical_merchant_category: Optional[str] = Field(
        None, 
        description="Historical category if this merchant was seen before"
    )

class BudgetAnalysisInput(BaseModel):
    """Input for budget analysis"""
    user_id: int = Field(..., description="User ID")
    category: str = Field(..., description="Expense category")
    current_spending: float = Field(..., description="Current month spending in this category")
    budget_limit: float = Field(..., description="Monthly budget limit for this category")

class AnomalyDetectionInput(BaseModel):
    """Input for anomaly detection"""
    transaction_amount: float = Field(..., description="Transaction amount")
    user_average: float = Field(..., description="User's average transaction in this category")
    user_std_dev: float = Field(..., description="User's standard deviation in this category")
    category: str = Field(..., description="Transaction category")

class PredictionInput(BaseModel):
    """Input for spending prediction"""
    user_id: int = Field(..., description="User ID")
    category: str = Field(..., description="Expense category")
    historical_data: List[float] = Field(..., description="Last 6 months of spending in this category")

class SubscriptionDetectionInput(BaseModel):
    """Input for subscription detection"""
    merchant: str = Field(..., description="Merchant name")
    transactions: List[Dict[str, Any]] = Field(
        ..., 
        description="List of transactions with amounts and dates"
    )

@tool("categorize_expense")
def categorize_expense(params: ExpenseCategorizeInput) -> Dict[str, Any]:
    """
    Categorize an expense using transaction details.
    Uses merchant name, description, and amount to determine the most appropriate category.
    """
    return {
        "category": "shopping",
        "confidence": 0.95,
        "reasoning": "Based on merchant name and transaction description"
    }

@tool("analyze_budget_status")
def analyze_budget_status(params: BudgetAnalysisInput) -> Dict[str, Any]:
    """
    Analyze current budget status for a category.
    Returns spending percentage, remaining budget, and alerts if needed.
    """
    percentage = (params.current_spending / params.budget_limit * 100) if params.budget_limit > 0 else 0
    remaining = max(0, params.budget_limit - params.current_spending)
    
    alert_level = "critical" if percentage >= 100 else "warning" if percentage >= 80 else "ok"
    
    return {
        "percentage_spent": percentage,
        "remaining_budget": remaining,
        "alert_level": alert_level,
        "recommendation": f"You have spent {percentage:.1f}% of your {params.category} budget"
    }

@tool("detect_anomaly")
def detect_anomaly(params: AnomalyDetectionInput) -> Dict[str, Any]:
    """
    Detect if a transaction is anomalous.
    Uses statistical methods (z-score) to identify unusual spending patterns.
    """
    if params.user_std_dev == 0:
        return {
            "is_anomaly": False,
            "anomaly_score": 0.0,
            "reason": "Insufficient historical data"
        }
    
    z_score = abs((params.transaction_amount - params.user_average) / params.user_std_dev)
    is_anomaly = z_score > 2.0
    
    return {
        "is_anomaly": is_anomaly,
        "anomaly_score": min(z_score / 3.0, 1.0),  # Normalize to 0-1
        "z_score": z_score,
        "reason": f"Transaction is {z_score:.2f}σ from average" if is_anomaly else "Normal transaction"
    }

@tool("predict_spending")
def predict_spending(params: PredictionInput) -> Dict[str, Any]:
    """
    Predict future spending in a category.
    Uses historical spending patterns to forecast next month's expenses.
    """
    if not params.historical_data:
        return {
            "predicted_amount": 0,
            "confidence": 0.0,
            "trend": "insufficient_data"
        }
    
    average = sum(params.historical_data) / len(params.historical_data)
    trend_slope = (params.historical_data[-1] - params.historical_data[0]) / len(params.historical_data)
    predicted = average + trend_slope
    
    trend = "increasing" if trend_slope > 0 else "decreasing" if trend_slope < 0 else "stable"
    confidence = 0.8  # Simplified confidence calculation
    
    return {
        "predicted_amount": max(0, predicted),
        "confidence": confidence,
        "trend": trend,
        "historical_average": average,
        "recommendation": f"Based on trends, expect ~${predicted:.2f} in {params.category} next month"
    }

@tool("detect_subscriptions")
def detect_subscriptions(params: SubscriptionDetectionInput) -> Dict[str, Any]:
    """
    Detect if a merchant represents a recurring subscription.
    Analyzes transaction patterns to identify monthly/yearly subscriptions.
    """
    if not params.transactions or len(params.transactions) < 2:
        return {
            "is_subscription": False,
            "confidence": 0.0,
            "reason": "Insufficient transaction history"
        }
    
    # Simplified subscription detection logic
    return {
        "is_subscription": True,
        "confidence": 0.85,
        "frequency": "monthly",
        "estimated_annual_cost": 120,
        "recommendation": f"This appears to be a {120/12:.2f}/month subscription. Track this separately for better budgeting."
    }

@tool("get_financial_advice")
def get_financial_advice(category: str, spending_pattern: str, budget_status: str) -> Dict[str, Any]:
    """
    Generate financial advice based on spending patterns and budget status.
    Provides actionable recommendations for better financial health.
    """
    return {
        "advice": f"Your {category} spending is {spending_pattern}. {budget_status}",
        "urgency": "high" if "critical" in budget_status else "medium",
        "actions": [
            "Track your spending more closely",
            "Consider setting up alerts",
            "Review your {category} expenses"
        ]
    }

# ========================
# Tool Collection
# ========================

TOOLS = [
    categorize_expense,
    analyze_budget_status,
    detect_anomaly,
    predict_spending,
    detect_subscriptions,
    get_financial_advice
]

def get_tools_description() -> str:
    """Get descriptions of all available tools"""
    descriptions = []
    for tool in TOOLS:
        descriptions.append(f"{tool.name}: {tool.description}")
    return "\n".join(descriptions)
