from langgraph.graph import StateGraph, END
from app.agents.agents import AgentState, finance_agents
import logging

logger = logging.getLogger(__name__)

def create_finance_graph():
    """Create the LangGraph for financial agent orchestration"""
    
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("planner", finance_agents.planner_node)
    workflow.add_node("budget_agent", finance_agents.budget_node)
    workflow.add_node("prediction_agent", finance_agents.prediction_node)
    workflow.add_node("fraud_agent", finance_agents.fraud_node)
    workflow.add_node("subscription_agent", finance_agents.subscription_node)
    workflow.add_node("advisor_agent", finance_agents.advisor_node)
    
    # Set entry point
    workflow.set_entry_point("planner")
    
    # Add conditional edges from planner
    def route_from_planner(state: AgentState):
        return state["current_agent"]
    
    workflow.add_conditional_edges(
        "planner",
        route_from_planner,
        {
            "budget_agent": "budget_agent",
            "prediction_agent": "prediction_agent",
            "fraud_agent": "fraud_agent",
            "subscription_agent": "subscription_agent",
            "advisor_agent": "advisor_agent"
        }
    )
    
    # All specialized agents go to END
    workflow.add_edge("budget_agent", END)
    workflow.add_edge("prediction_agent", END)
    workflow.add_edge("fraud_agent", END)
    workflow.add_edge("subscription_agent", END)
    workflow.add_edge("advisor_agent", END)
    
    return workflow.compile()

# Compile the graph
finance_graph = create_finance_graph()
