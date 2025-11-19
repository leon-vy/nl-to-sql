from langgraph.graph import StateGraph, END
from state_agent import AgentState
from nodes import parse_input, analyze_query, format_output, execute_bigquery

def create_nl_to_sql_agent(checkpointer=None):
        
    workflow = StateGraph(AgentState)
    
    workflow.add_node("parse_input", parse_input)
    workflow.add_node("analyze_query", analyze_query)
    workflow.add_node("format_output", format_output)
    workflow.add_node("execute_bigquery", execute_bigquery)
    
    workflow.set_entry_point("parse_input")
    workflow.add_edge("parse_input", "analyze_query")
    workflow.add_conditional_edges(
        "analyze_query",
        lambda state: "execute_bigquery" if not state.get("needs_clarification", True) else "format_output",
        {
            "execute_bigquery": "execute_bigquery",
            "format_output": END
        }
    )
    workflow.add_edge("execute_bigquery", "format_output")
    workflow.add_edge("format_output", END)
    
    app = workflow.compile(checkpointer=checkpointer)
    
    return app