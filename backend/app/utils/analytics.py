from typing import Any, Optional, Dict
from datetime import datetime, timedelta
import pandas as pd
from sqlalchemy.orm import Session
from app.models.models import Transaction, Budget, TransactionCategory
from app.core.config import settings
import logging
from dateutil.relativedelta import relativedelta

logger = logging.getLogger(__name__)

class FinanceAnalyzer:
    """Analyze financial data"""
    
    @staticmethod
    def calculate_category_spending(
        transactions: list,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> Dict[str, float]:
        """Calculate spending by category"""
        category_spending = {}
        
        for transaction in transactions:
            if transaction.category not in category_spending:
                category_spending[transaction.category] = 0
            category_spending[transaction.category] += transaction.amount
        
        return category_spending
    
    @staticmethod
    def detect_spending_trends(
        transactions: list,
        days: int = 30
    ) -> Dict[str, str]:
        """Detect spending trends"""
        if len(transactions) < 2:
            return {}
        
        df = pd.DataFrame([
            {
                'category': t.category,
                'amount': t.amount,
                'date': t.transaction_date
            }
            for t in transactions
        ])
        
        if df.empty:
            return {}
        
        # Get current month and previous month
        now = datetime.now()
        current_month = df[df['date'] >= now - timedelta(days=days)]
        previous_month = df[(df['date'] >= now - timedelta(days=60)) & 
                           (df['date'] < now - timedelta(days=30))]
        
        trends = {}
        for category in df['category'].unique():
            current = current_month[current_month['category'] == category]['amount'].sum()
            previous = previous_month[previous_month['category'] == category]['amount'].sum()
            
            if previous == 0:
                trend = "up" if current > 0 else "stable"
            else:
                change_pct = ((current - previous) / previous) * 100
                if change_pct > 10:
                    trend = "up"
                elif change_pct < -10:
                    trend = "down"
                else:
                    trend = "stable"
            
            trends[category] = trend
        
        return trends
    
    @staticmethod
    def identify_anomalies(
        transactions: list,
        threshold: float = 2.0  # Standard deviations
    ) -> list:
        """Identify anomalous transactions using statistical methods"""
        if len(transactions) < 3:
            return []
        
        df = pd.DataFrame([
            {
                'id': t.id,
                'amount': t.amount,
                'category': t.category
            }
            for t in transactions
        ])
        
        anomalies = []
        
        for category in df['category'].unique():
            cat_df = df[df['category'] == category]
            if len(cat_df) < 3:
                continue
            
            mean = cat_df['amount'].mean()
            std = cat_df['amount'].std()
            
            for idx, row in cat_df.iterrows():
                if std > 0:
                    z_score = abs((row['amount'] - mean) / std)
                    if z_score > threshold:
                        anomalies.append({
                            'transaction_id': row['id'],
                            'z_score': z_score,
                            'reason': f"Amount {row['amount']} is {z_score:.2f}σ from mean {mean:.2f}"
                        })
        
        return anomalies
    
    @staticmethod
    def detect_subscriptions(
        transactions: list
    ) -> list:
        """Detect likely subscription/recurring payments"""
        if len(transactions) < 2:
            return []
        
        df = pd.DataFrame([
            {
                'id': t.id,
                'amount': t.amount,
                'merchant': t.merchant,
                'date': t.transaction_date
            }
            for t in transactions
        ])
        
        subscriptions = []
        
        # Group by merchant and amount
        grouped = df.groupby(['merchant', 'amount'])
        
        for (merchant, amount), group in grouped:
            if len(group) >= 2:
                # Check if payments are roughly monthly
                group = group.sort_values('date')
                dates = group['date'].values
                
                if len(dates) >= 2:
                    intervals = [(dates[i] - dates[i-1]).days for i in range(1, len(dates))]
                    avg_interval = sum(intervals) / len(intervals)
                    
                    # If average interval is between 25-35 days, likely monthly subscription
                    if 25 <= avg_interval <= 35:
                        subscriptions.append({
                            'merchant': merchant,
                            'amount': amount,
                            'frequency': 'monthly',
                            'occurrence_count': len(group),
                            'average_interval': avg_interval
                        })
        
        return subscriptions

finance_analyzer = FinanceAnalyzer()
