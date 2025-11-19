from configs import (
    SCHEMA_GADS, GADS_COLUMNS_DESCRIPTION,
    SCHEMA_META, META_COLUMNS_DESCRIPTION,
    SCHEMA_DV360, DV360_COLUMNS_DESCRIPTION
)
from graphe import create_nl_to_sql_agent
from langgraph.checkpoint.sqlite import SqliteSaver

class NLToSQLAgent:
    def __init__(self, schema: str = None, table_columns_description: dict = None):
        # Rest of your init
        self.schema = schema or SCHEMA_GADS
        self.table_columns_description = table_columns_description or GADS_COLUMNS_DESCRIPTION
        self.conversation_history = []
    
    def update_schema(self, schema: str, table_columns_description: dict):
        """Met à jour le schéma et les descriptions de colonnes"""
        self.schema = schema
        self.table_columns_description = table_columns_description
        self.conversation_history = []
    
    def query(self, natural_language_query: str) -> dict:
        with SqliteSaver.from_conn_string("checkpoints.db") as checkpointer:
            agent = create_nl_to_sql_agent(checkpointer=checkpointer)
            initial_state = {
                "natural_language_query": natural_language_query,
                "conversation_history": self.conversation_history.copy(),
                "result": None,
                "table_schema": self.schema,
                "table_columns_description": self.table_columns_description,
                "error": None,
                "needs_clarification": False,
                "csv_result": None
            }
            
            config = {"configurable": {"thread_id": "user_session_123_leon"}}
            result = agent.invoke(initial_state, config)
        #result = self.agent.invoke(initial_state)

        
        # Formater la sortie
        if result["error"]:
            output = {
                "success": False,
                "error": result["error"],
                "needs_clarification": False
            }
        elif result["needs_clarification"]:
            clarification = result["result"]
            output = {
                "success": False,
                "needs_clarification": True,
                "issues": clarification.issues,
                "follow_up_questions": [
                    {
                        "question": q.question,
                        "reason": q.reason,
                        "suggestions": q.suggestions
                    }
                    for q in clarification.follow_up_questions
                ],
                "partial_understanding": clarification.partial_understanding
            }
        else:
            sql_output = result["result"]
            output = {
                "success": True,
                "needs_clarification": False,
                "sql": sql_output.sql_query,
                "query_type": sql_output.query_type,
                "tables_used": sql_output.tables_used,
                "explanation": sql_output.explanation,
                "confidence": sql_output.confidence,
                "assumptions": sql_output.assumptions,
                "csv_result": result.get("csv_result")
            }
            
            self.conversation_history.append({
                "question": natural_language_query,
                "answer": sql_output.sql_query
            })
        
        return output
    
    def reset(self):
        """Réinitialise l'historique de conversation"""
        self.conversation_history = []

    def close(self):
        if hasattr(self, '_checkpointer_cm'):
            self._checkpointer_cm.__exit__(None, None, None)