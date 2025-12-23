from .states import AgentState
from nl_to_sql.configs.configs import SCHEMA_GADS, GADS_COLUMNS_DESCRIPTION
from nl_to_sql.agent.agent_tools import execute_bigquery_sql
from nl_to_sql.utils import ClarificationNeeded
from nl_to_sql.agent.analyser_agent import analyze_query_agent

from dotenv import load_dotenv

load_dotenv()

def parse_input(state: AgentState) -> AgentState:
    """Parse et valide l'input"""
    if not state.get("natural_language_query"):
        state["error"] = "Requête vide"
        return state
    
    if not state.get("table_schema"):
        state["table_schema"] = SCHEMA_GADS
    
    if not state.get("table_columns_description"):
        state["table_columns_description"] = GADS_COLUMNS_DESCRIPTION
    
    if not state.get("conversation_history"):
        state["conversation_history"] = []
    
    state["error"] = None
    state["needs_clarification"] = False
    return state

def analyze_query_node(state: AgentState) -> AgentState:
    """
    Node qui analyse la requête et détermine si elle est claire ou nécessite des clarifications
    """
    
    if state.get("error"):
        return state
    
    try:
        result = analyze_query_agent(state)
        
        state["result"] = result
        state["needs_clarification"] = isinstance(result, ClarificationNeeded)
        state["error"] = None
        
    except Exception as e:
        error_msg = str(e)
        
        # Handle specific API errors
        if "529" in error_msg or "overloaded" in error_msg.lower():
            state["error"] = "Le service Google Gemini est temporairement surchargé. Veuillez réessayer dans quelques instants."
        elif "401" in error_msg or "authentication" in error_msg.lower():
            state["error"] = "Erreur d'authentification avec l'API Google Gemini. Vérifiez votre clé API dans le fichier .env"
        elif "429" in error_msg or "rate limit" in error_msg.lower():
            state["error"] = "Limite de taux dépassée. Veuillez patienter avant de réessayer."
        elif "api_key" in error_msg.lower() or "api key" in error_msg.lower() or "google_api_key" in error_msg.lower():
            state["error"] = "Clé API Google Gemini manquante ou invalide. Vérifiez votre fichier .env (GOOGLE_API_KEY)"
        else:
            state["error"] = f"Erreur lors de l'analyse: {error_msg}"
        
        state["result"] = None
    
    return state


def execute_bigquery(state: AgentState) -> AgentState:
    if state.get("needs_clarification"):
        return state
    
    if state.get("error") or not state.get("result"):
        state["error"] = state.get("error") or "No result available to execute"
        return state
    
    sql = state["result"].sql_query
    csv_result = execute_bigquery_sql.invoke({"sql": sql})
    state["csv_result"] = csv_result
    return state

def route_after_analysis(state: AgentState) -> str:
    """Route vers la fin ou vers la génération selon le besoin de clarification"""
    if state.get("error"):
        return "end"
    
    if state.get("needs_clarification"):
        return "end" 
    else:
        return "end"

def format_output(state: AgentState) -> AgentState:
    """Formate l'output final"""
    return state