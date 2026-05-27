from typing import Any, Dict, List, Optional, Annotated, TypedDict
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from app.core.config import settings
import json
import logging
from datetime import datetime
from langgraph.graph import StateGraph, END
from langgraph.prebuilt.tool_node import ToolNode
import operator

logger = logging.getLogger(__name__)

# ========================
# State Definition
# ========================

class AgentState(TypedDict):
    """State for the multi-agent finance system"""
    messages: Annotated[List[BaseMessage], operator.add]
    user_id: int
    current_agent: str
    tool_calls: List[Dict[str, Any]]
    final_response: Optional[str]
    context: Dict[str, Any]

# ========================
# LLM Initialization
# ========================

def get_model(temperature: float = 0.7):
    """Get the primary LLM model"""
    if settings.google_api_key:
        return ChatGoogleGenerativeAI(
            model=settings.gemini_model,
            temperature=temperature,
            google_api_key=settings.google_api_key
        )
    return ChatOpenAI(
        model=settings.openai_model,
        temperature=temperature,
        api_key=settings.openai_api_key
    )

# ========================
# Specialized Agents
# ========================

class FinanceAgents:
    """Specialized agents for financial tasks"""
    
    def __init__(self):
        self.model = get_model()
        
    async def planner_node(self, state: AgentState) -> Dict[str, Any]:
        """Planner/Router agent that directs the query"""
        system_prompt = """You are an AI Finance Planner. 
Analyze the user's request and route it to one of these specialists:
- budget_agent: For budget tracking, limits, and category analysis.
- prediction_agent: For forecasting spending and trends.
- fraud_agent: For suspicious activity and anomaly detection.
- subscription_agent: For recurring payments and subscriptions.
- advisor_agent: For general advice, savings strategies, and questions.

Respond with the agent name only in the 'next_agent' field of your thought process."""
        
        messages = [SystemMessage(content=system_prompt)] + state["messages"]
        response = await self.model.ainvoke(messages)
        
        # Simple extraction logic (can be more robust with tool calling)
        content = response.content.lower()
        next_agent = "advisor_agent"
        if "budget" in content: next_agent = "budget_agent"
        elif "predict" in content or "forecast" in content: next_agent = "prediction_agent"
        elif "fraud" in content or "suspicious" in content: next_agent = "fraud_agent"
        elif "subscription" in content: next_agent = "subscription_agent"
        
        return {"current_agent": next_agent}

    async def budget_node(self, state: AgentState) -> Dict[str, Any]:
        """Budget analysis agent"""
        system_prompt = "You are a Budget Specialist. Analyze the provided budget data and give insights."
        # Inject budget data from context
        budget_context = f"Budget Data: {json.dumps(state['context'].get('budget_data', {}))}"
        messages = [SystemMessage(content=system_prompt), HumanMessage(content=budget_context)] + state["messages"]
        response = await self.model.ainvoke(messages)
        return {"messages": [AIMessage(content=response.content)], "final_response": response.content}

    async def prediction_node(self, state: AgentState) -> Dict[str, Any]:
        """Spending prediction agent"""
        system_prompt = "You are a Financial Forecaster. Predict future spending based on historical data."
        history_context = f"Historical Data: {json.dumps(state['context'].get('historical_data', {}))}"
        messages = [SystemMessage(content=system_prompt), HumanMessage(content=history_context)] + state["messages"]
        response = await self.model.ainvoke(messages)
        return {"messages": [AIMessage(content=response.content)], "final_response": response.content}

    async def fraud_node(self, state: AgentState) -> Dict[str, Any]:
        """Fraud detection agent"""
        system_prompt = "You are a Fraud Detection Expert. Identify anomalies in recent transactions."
        tx_context = f"Transaction Data: {json.dumps(state['context'].get('transaction_data', {}))}"
        messages = [SystemMessage(content=system_prompt), HumanMessage(content=tx_context)] + state["messages"]
        response = await self.model.ainvoke(messages)
        return {"messages": [AIMessage(content=response.content)], "final_response": response.content}

    async def subscription_node(self, state: AgentState) -> Dict[str, Any]:
        """Subscription management agent"""
        system_prompt = "You are a Subscription Manager. Analyze recurring payments."
        sub_context = f"Subscription Data: {json.dumps(state['context'].get('subscription_data', {}))}"
        messages = [SystemMessage(content=system_prompt), HumanMessage(content=sub_context)] + state["messages"]
        response = await self.model.ainvoke(messages)
        return {"messages": [AIMessage(content=response.content)], "final_response": response.content}

    async def advisor_node(self, state: AgentState) -> Dict[str, Any]:
        """General financial advisor"""
        system_prompt = "You are a Personal Financial Advisor. Provide helpful and actionable advice."
        summary_context = f"Financial Summary: {json.dumps(state['context'].get('summary', {}))}"
        messages = [SystemMessage(content=system_prompt), HumanMessage(content=summary_context)] + state["messages"]
        response = await self.model.ainvoke(messages)
        return {"messages": [AIMessage(content=response.content)], "final_response": response.content}

# Instantiate agents
finance_agents = FinanceAgents()
