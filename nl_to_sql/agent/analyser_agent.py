from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.messages import HumanMessage, SystemMessage
from nl_to_sql.agent.agent_tools import generate_sql, request_clarification
from nl_to_sql.utils import SQLOutput, ClarificationNeeded
import os
from dotenv import load_dotenv
from nl_to_sql.graph_system.states import AgentState
from nl_to_sql.agent.agent_prompt import system_prompt


load_dotenv()

def analyze_query_agent(state: AgentState):
    """
    Fonction agent qui analyse la requête et retourne soit SQLOutput soit ClarificationNeeded
    """
    
    # Initialiser le modèle Gemini Flash avec structured output
    llm = ChatGoogleGenerativeAI(
        model="gemini-flash-latest",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0
    )
    
    # Utiliser .bind_tools() pour forcer un des deux types
    structured_llm = llm.bind_tools(
        tools=[generate_sql, request_clarification],
        tool_choice="any"  # force Gemini à choisir l'un des deux
    )
    
    # Construire l'historique de conversation
    conversation_context = ""
    if state["conversation_history"]:
        conversation_context = "\n\nHistorique de la conversation:\n"
        for turn in state["conversation_history"]:
            conversation_context += f"User: {turn['question']}\n"
            conversation_context += f"Assistant: {turn['answer']}\n"
    
    user_prompt = f"Analyse cette requête: {state['natural_language_query']}"
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ]
    response = structured_llm.invoke(messages)

    if not response.tool_calls:
        raise Exception("Gemini n'a appelé aucun outil – réponse inattendue")

    tool_call = response.tool_calls[0]
    
    # Handle both dict and object formats
    tool_name = tool_call.get("name") if isinstance(tool_call, dict) else tool_call.name
    tool_args = tool_call.get("args") if isinstance(tool_call, dict) else tool_call.args
    
    # Handle nested output structure
    if isinstance(tool_args, dict) and "output" in tool_args:
        output_data = tool_args["output"]
    else:
        output_data = tool_args

    if tool_name == "generate_sql":
        return SQLOutput(**output_data)
    elif tool_name == "request_clarification":
        return ClarificationNeeded(**output_data)
    else:
        raise Exception(f"Outil inconnu: {tool_name}")