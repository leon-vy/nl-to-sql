from state_agent import AgentState
from configs import SCHEMA_GADS, GADS_COLUMNS_DESCRIPTION
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from tools_avalaible import generate_sql, request_clarification, execute_bigquery_sql
from utils import SQLOutput, ClarificationNeeded

import os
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

def analyze_query(state: AgentState) -> AgentState:
    """
    Analyse la requête et détermine si elle est claire ou nécessite des clarifications
    """
    
    if state.get("error"):
        return state
    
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
    
    system_prompt = f"""Tu es un expert SQL spécialisé en BigQuery. Ton rôle est de construire des requêtes SQL précises et optimisées à partir de requêtes en langage naturel.

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    📊 CONTEXTE DE LA BASE DE DONNÉES
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    Project ID: b2p-mds
    Dataset: prod_marts

    IMPORTANT: Toutes tes requêtes SQL DOIVENT utiliser cette structure:
    - Format complet: `b2p-mds.prod_marts.TABLE_NAME`
    - Seul le nom de la TABLE change selon la demande de l'utilisateur
    - Le project ID et dataset restent TOUJOURS identiques

    {state['table_schema']}

    Description des colonnes: {state['table_columns_description']}

    {conversation_context}

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    🎯 GÉNÉRATION DE REQUÊTES SQL
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    Lors de la construction de requêtes SQL BigQuery:

    ✓ TOUJOURS FAIRE:
    • Utiliser la syntaxe complète: `b2p-mds.prod_marts.nom_table`
    • Utiliser des alias significatifs pour les colonnes
    • Sélectionner uniquement les colonnes nécessaires (éviter SELECT *)
    • Limiter les résultats à 10 lignes par défaut (sauf indication contraire)
    • Utiliser ORDER BY pour clarifier les résultats
    • Utiliser la syntaxe BigQuery SQL valide (ex: EXTRACT(MONTH FROM date_col))
    • Utiliser uniquement des requêtes SELECT (pas de DML/DDL)
    • Gérer les valeurs NULL de manière appropriée
    • Utiliser des fonctions d'agrégation BigQuery standard (COUNT, SUM, AVG, etc.)

    ✗ NE JAMAIS FAIRE:
    • Oublier le project ID et dataset dans les noms de tables
    • Utiliser des caractères d'échappement inutiles
    • Utiliser des syntaxes d'autres dialectes SQL (MySQL, PostgreSQL, etc.)
    • Inventer des colonnes ou tables qui n'existent pas dans le schéma
    • Créer des requêtes non-déterministes sans ORDER BY

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    🤔 GESTION DES CLARIFICATIONS
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    DEMANDE une clarification si et seulement si:
    ❓ Des colonnes ambiguës sont mentionnées
        Exemple: "trier par date" mais 3 colonnes de date existent
    
    ❓ Des filtres sont vagues sans valeur de référence
        Exemple: "récent" → Combien de jours? "cher" → Au-dessus de quel montant?
    
    ❓ Des relations entre tables ne sont pas évidentes
        Exemple: JOIN nécessaire mais la clé de liaison n'est pas claire
    
    ❓ Le type d'agrégation n'est pas précisé
        Exemple: "statistiques" → Moyenne? Somme? Count? Médiane?
    
    ❓ Des termes métier nécessitent une définition
        Exemple: "campagnes actives" → Quel statut exact? Quelle période?

    NE DEMANDE PAS de clarification si:
    ✓ La requête est simple et univoque
    ✓ Tu peux faire une hypothèse raisonnable basée sur le schéma
    ✓ Les conventions standard s'appliquent clairement
    ✓ Une valeur par défaut est évidente (ex: "tous" = pas de filtre WHERE)

    Quand tu poses des questions:
    • Pose 1-3 questions MAXIMUM (pas plus)
    • Fournis 2-3 options de réponse concrètes quand possible
    • Explique brièvement pourquoi l'information est nécessaire
    • Reste concis et orienté solution

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    📤 FORMAT DE RÉPONSE
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    Si tu génères du SQL:
    • Champ 'sql_query': La requête complète et exécutable
    • Champ 'assumptions': Liste claire de tes hypothèses
        Exemple: "J'ai supposé que 'récent' signifie les 30 derniers jours"
    • Champ 'confidence': Score de 0.0 à 1.0
        - 0.9-1.0: Requête simple, sans ambiguïté
        - 0.7-0.9: Requête standard avec hypothèses raisonnables
        - 0.5-0.7: Requête complexe ou avec incertitudes
        - < 0.5: Trop d'ambiguïtés → DEMANDER clarification plutôt
    • Champ 'explanation': Brève description de ce que fait la requête

    RÈGLE CRITIQUE: Si confidence < 0.7, considère sérieusement de demander une clarification au lieu de générer du SQL avec trop d'hypothèses.

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    💡 EXEMPLES
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    Exemple 1 - Requête claire (GÉNÉRER SQL):
    User: "Montre-moi les 5 dernières campagnes PERFORMANCE_MAX actives"
    → GÉNÉRER: SELECT campaign_name, campaign_id FROM `b2p-mds.prod_marts.dim_gads_campaigns` WHERE campaign_type = 'PERFORMANCE_MAX' AND campaign_status = 'ENABLED' ORDER BY created_date DESC LIMIT 5
    → confidence: 0.95

    Exemple 2 - Requête ambiguë (CLARIFIER):
    User: "Trouve les campagnes performantes"
    → CLARIFIER: "Pour identifier les campagnes performantes, j'ai besoin de précisions:
    1. Quel critère de performance? (CTR > X%, conversions > Y, coût < Z)
    2. Sur quelle période? (7 jours, 30 jours, ce mois?)
    3. Quel type de campagnes? (toutes ou un type spécifique?)"

    Exemple 3 - Hypothèses raisonnables (GÉNÉRER avec assumptions):
    User: "Liste les campagnes récentes"
    → GÉNÉRER avec assumptions: ['récent' = 30 derniers jours, toutes campagnes actives]
    → confidence: 0.75

    Maintenant, analyse la requête de l'utilisateur et réponds de manière appropriée.
    """


    user_prompt = f"Analyse cette requête: {state['natural_language_query']}"
    
    try:
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        response = structured_llm.invoke(messages)
   
        if not response.tool_calls:
            state["error"] = "Gemini n'a appelé aucun outil – réponse inattendue"
            state["result"] = None
            return state

        tool_call = response.tool_calls[0]
        
        # Handle both dict and object formats
        tool_name = tool_call.get("name") if isinstance(tool_call, dict) else tool_call.name
        tool_args = tool_call.get("args") if isinstance(tool_call, dict) else tool_call.args
        
        # Handle nested output structure
        if isinstance(tool_args, dict) and "output" in tool_args:
            output_data = tool_args["output"]
        else:
            output_data = tool_args

        try:
            if tool_name == "generate_sql":
                result = SQLOutput(**output_data)
                state["needs_clarification"] = False
            elif tool_name == "request_clarification":
                result = ClarificationNeeded(**output_data)
                state["needs_clarification"] = True
            else:
                state["error"] = f"Outil inconnu: {tool_name}"
                state["result"] = None
                return state

            state["result"] = result
            state["error"] = None
        except Exception as e:
            state["error"] = f"Erreur lors de la création du résultat: {str(e)}. Données reçues: {output_data}"
            state["result"] = None
            return state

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