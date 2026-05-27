from typing import Dict, Any, Optional, List
from app.agents.graph import finance_graph
from app.agents.agents import AgentState
from langchain_core.messages import HumanMessage, AIMessage
import logging
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class FinanceAgentWorkflow:
    """Orchestrator for the LangGraph-based multi-agent system"""
    
    async def process_user_query(
        self,
        user_id: int,
        message: str,
        context: Optional[Dict[str, Any]] = None,
        db: Optional[Session] = None
    ) -> Dict[str, Any]:
        """Process a user query through the LangGraph"""
        
        try:
            # Prepare initial state
            messages = []
            if context and "conversation_history" in context:
                for msg in context["conversation_history"]:
                    if msg["role"] == "user":
                        messages.append(HumanMessage(content=msg["content"]))
                    elif msg["role"] == "assistant":
                        messages.append(AIMessage(content=msg["content"]))
            
            messages.append(HumanMessage(content=message))

            # Gather data context from DB
            data_context = await self._gather_all_context(user_id, db)
            
            initial_state: AgentState = {
                "messages": messages,
                "user_id": user_id,
                "current_agent": "planner",
                "tool_calls": [],
                "final_response": None,
                "context": data_context
            }
            
            # Execute the graph
            logger.info(f"Executing finance graph for user {user_id}")
            final_state = await finance_graph.ainvoke(initial_state)
            
            return {
                "success": True,
                "user_id": user_id,
                "response": final_state.get("final_response"),
                "agent_used": final_state.get("current_agent")
            }
            
        except Exception as e:
            logger.error(f"Error in process_user_query: {str(e)}")
            return {
                "success": False,
                "user_id": user_id,
                "error": str(e),
                "response": "I'm sorry, I encountered an error processing your request."
            }

    async def _gather_all_context(self, user_id: int, db: Optional[Session]) -> Dict[str, Any]:
        """Gather all necessary financial context for the agents"""
        if not db:
            return {}
            
        # This mirrors the logic previously in workflow.py but consolidated
        # In a real app, these would be separate service calls
        context = {
            "budget_data": self._get_budget_data(user_id, db),
            "historical_data": self._get_historical_spending_data(user_id, db),
            "transaction_data": self._get_recent_transactions(user_id, db),
            "subscription_data": self._get_subscription_data(user_id, db),
            "summary": self._get_user_financial_summary(user_id, db)
        }
        return context

    # Helper methods (re-used from previous version for brevity, but could be improved)
    def _get_budget_data(self, user_id: int, db: Session) -> Dict[str, Any]:
        from app.models.models import Budget, Transaction
        current_month = datetime.now().strftime("%Y-%m")
        budgets = db.query(Budget).filter(Budget.user_id == user_id, Budget.month == current_month).all()
        return {"budgets": [{"category": b.category, "limit": b.monthly_limit} for b in budgets]}

    def _get_historical_spending_data(self, user_id: int, db: Session) -> Dict[str, Any]:
        from app.models.models import Transaction
        from sqlalchemy import func
        trends = db.query(Transaction.category, func.sum(Transaction.amount)).filter(Transaction.user_id == user_id).group_by(Transaction.category).all()
        return {"trends": [{"category": t[0], "amount": float(t[1])} for t in trends]}

    def _get_recent_transactions(self, user_id: int, db: Session) -> List[Dict[str, Any]]:
        from app.models.models import Transaction
        txs = db.query(Transaction).filter(Transaction.user_id == user_id).order_by(Transaction.transaction_date.desc()).limit(10).all()
        return [{"amount": t.amount, "category": t.category, "merchant": t.merchant} for t in txs]

    def _get_subscription_data(self, user_id: int, db: Session) -> Dict[str, Any]:
        from app.models.models import Transaction
        subs = db.query(Transaction).filter(Transaction.user_id == user_id, Transaction.is_subscription == True).all()
        return {"subscriptions": [{"merchant": s.merchant, "amount": s.amount} for s in subs]}

    def _get_user_financial_summary(self, user_id: int, db: Session) -> Dict[str, Any]:
        from app.models.models import Transaction
        from sqlalchemy import func
        total_spent = db.query(func.sum(Transaction.amount)).filter(Transaction.user_id == user_id).scalar() or 0
        return {"total_spent": float(total_spent)}

# Singleton instance
workflow = FinanceAgentWorkflow()
