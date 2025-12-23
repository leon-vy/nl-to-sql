import streamlit as st
import pandas as pd
from io import StringIO, BytesIO 
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from nl_to_sql.interface import NLToSQLAgent
from nl_to_sql.configs.configs import (
    SCHEMA_GADS, GADS_COLUMNS_DESCRIPTION,
    SCHEMA_META, META_COLUMNS_DESCRIPTION,
    SCHEMA_DV360, DV360_COLUMNS_DESCRIPTION
)

# Configuration de la page
st.set_page_config(
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Style CSS personnalisé pour correspondre au screenshot
st.markdown("""
<style>
    /* Fixer la hauteur de la page entière */
    .main .block-container {
        max-width: 100%;
        padding-top: 1rem;
        padding-bottom: 1rem;
    }
    
    /* Fixer la hauteur du body */
    .stApp {
        overflow: hidden;
    }
    
    /* En-tête principal */
    .main-header {
        text-align: center;
        color: #2c3e50;
        font-size: 2.5rem;
        font-weight: 700;
        padding: 1rem 0;
        margin-bottom: 2rem;
    }
    
    /* Conteneurs des colonnes */
    [data-testid="column"] {
        padding: 0.5rem;
    }
    
    /* Sous-titres des sections */
    .section-title {
        font-size: 1.3rem;
        font-weight: 600;
        color: #2c3e50;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #e0e0e0;
    }
    
    /* Zone de chat */
    .stChatMessage {
        padding: 0.75rem;
        margin-bottom: 0.5rem;
    }
    
    /* Input en bas */
    .stChatInputContainer {
        position: sticky;
        bottom: 0;
        background: white;
        padding-top: 1rem;
    }
    
    /* Code SQL - Conteneur fixe avec scroll */
    .sql-container {
        max-height: 300px;
        overflow-y: auto;
        overflow-x: auto;
    }
    
    /* Code SQL */
    .stCodeBlock {
        background-color: #f8f9fa;
        border-radius: 8px;
    }
    
    /* Conteneurs scrollables */
    .scrollable-container {
        height: 600px;
        overflow-y: auto;
        padding-right: 0.5rem;
    }
    
    /* Fixer la hauteur des dataframes */
    div[data-testid="stDataFrame"] {
        max-height: 400px !important;
        overflow-y: auto !important;
        overflow-x: auto !important;
    }
    
    /* Assurer que le conteneur de la table ne s'agrandit pas */
    .stDataFrame {
        height: 400px !important;
        overflow: auto !important;
    }
    
    /* Fixer la hauteur de la colonne 2 */
    [data-testid="column"]:nth-child(2) {
        max-height: calc(100vh - 100px);
        overflow-y: auto;
    }
    
    /* Titre principal très compact */
    .main-title {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 1.5rem;
        font-weight: 700;
        margin: 0;
        padding: 0;
    }
</style>
""", unsafe_allow_html=True)

# === HEADER AVEC TITRE ET MENU ===
# Initialiser la sélection dans session_state
if "selected_platform" not in st.session_state:
    st.session_state.selected_platform = "Google Ads"

# Créer des colonnes pour titre à gauche et menu à droite
col_title, col_right = st.columns([3, 1])

with col_title:
    st.markdown('<h1 class="main-title">🤖 NL-to-SQL Agent</h1>', unsafe_allow_html=True)

with col_right:
    selected_platform = st.selectbox(
        "Plateforme",
        options=["Google Ads", "Meta", "DV360"],
        index=0 if st.session_state.selected_platform == "Google Ads" 
              else 1 if st.session_state.selected_platform == "Meta" 
              else 2,
        label_visibility="collapsed",  # Cache le label pour un look plus propre
        key="platform_selector"
    )
    # Mettre à jour session_state quand la sélection change
    if selected_platform != st.session_state.selected_platform:
        st.session_state.selected_platform = selected_platform
        # Optionnel: réinitialiser les résultats quand on change de plateforme
        st.session_state.current_sql = ""
        st.session_state.current_csv = ""
        st.session_state.messages = []

# === INITIALISATION ===
if "agent" not in st.session_state:
    st.session_state.agent = NLToSQLAgent()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_sql" not in st.session_state:
    st.session_state.current_sql = ""

if "current_csv" not in st.session_state:
    st.session_state.current_csv = ""

if "processing" not in st.session_state:
    st.session_state.processing = False

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

# Mapper les plateformes aux schémas
PLATFORM_CONFIGS = {
    "Google Ads": {
        "schema": SCHEMA_GADS,
        "columns": GADS_COLUMNS_DESCRIPTION
    },
    "Meta": {
        "schema": SCHEMA_META,
        "columns": META_COLUMNS_DESCRIPTION
    },
    "DV360": {
        "schema": SCHEMA_DV360,
        "columns": DV360_COLUMNS_DESCRIPTION
    }
}

# Mettre à jour le schéma de l'agent selon la plateforme sélectionnée
if "selected_platform" in st.session_state:
    platform_config = PLATFORM_CONFIGS.get(st.session_state.selected_platform)
    if platform_config:
        st.session_state.agent.update_schema(
            platform_config["schema"],
            platform_config["columns"]
        )

# === LAYOUT 2 COLONNES ===
col1, col2 = st.columns([1.8, 2.2])

# ==================== COLONNE 1 : CONVERSATION ====================
with col1:
    st.markdown('<div class="section-title">Conversation</div>', unsafe_allow_html=True)
    
    # Conteneur de chat avec hauteur fixe
    chat_container = st.container(height=550)
    
    with chat_container:
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                with st.chat_message("user", avatar="👤"):
                    st.write(msg["content"])
            elif msg["role"] == "assistant":
                with st.chat_message("assistant", avatar="🤖"):
                    if msg.get("is_processing"):
                        st.markdown("🔄 **Analyse en cours...**")
                        st.caption("Veuillez patienter pendant le traitement de votre requête")
                    else:
                        st.markdown(msg["content"])
            elif msg["role"] == "error":
                with st.chat_message("assistant", avatar="🤖"):
                    st.error(msg["content"])
    
    # Input de chat en bas
    prompt = st.chat_input("Ta question en langage naturel...")

# ==================== COLONNE 2 : SQL + CSV EMPILÉS ====================
with col2:
    # SQL en haut - Conteneur avec hauteur fixe
    st.markdown('<div class="section-title">Requête SQL générée</div>', unsafe_allow_html=True)
    
    # Conteneur scrollable pour le SQL
    sql_container = st.container(height=250)
    with sql_container:
        if st.session_state.current_sql:
            st.code(st.session_state.current_sql, language="sql", line_numbers=True)
        else:
            st.info("La requête SQL apparaîtra ici après votre question")
    
    # Espacement
    st.markdown("<br>", unsafe_allow_html=True)
    
    # CSV en bas - Conteneur avec hauteur fixe
    st.markdown('<div class="section-title">Résultats de la requête</div>', unsafe_allow_html=True)
    
    # Conteneur scrollable pour les résultats
    results_container = st.container(height=400)
    with results_container:
        if st.session_state.current_csv:
            csv_text = st.session_state.current_csv.strip()
            
            # Vérifier si c'est un message d'erreur ou un résultat vide
            if csv_text.startswith("Erreur BigQuery"):
                st.error(csv_text)
            elif csv_text == "Aucun résultat.":
                st.warning("⚠️ Aucun résultat trouvé pour cette requête.")
            else:
                try:
                    # Nettoyage du CSV (au cas où il y aurait du texte avant)
                    if "\n\n" in csv_text:
                        csv_text = csv_text.split("\n\n", 1)[1]
                    
                    # Parser le CSV
                    df = pd.read_csv(StringIO(csv_text))
                    
                    if df.empty:
                        st.warning("⚠️ Le résultat est vide.")
                    else:
                        # Afficher le nombre de lignes
                        st.caption(f"📊 {len(df)} ligne(s) trouvée(s)")
                        
                        # Afficher le dataframe avec hauteur fixe
                        st.dataframe(
                            df, 
                            use_container_width=True, 
                            hide_index=True, 
                            height=300
                        )
                        
                        # Bouton de téléchargement Excel
                        output = BytesIO()
                        with pd.ExcelWriter(output, engine='openpyxl') as writer:
                            df.to_excel(writer, index=False, sheet_name='Résultats')
                        excel_data = output.getvalue()
                        
                        st.download_button(
                            label="📥 Télécharger Excel",
                            data=excel_data,
                            file_name="resultats.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                            use_container_width=True
                        )
                except Exception as e:
                    # Si le parsing échoue, afficher le texte brut
                    st.code(csv_text, language="text")
                    st.error(f"❌ Erreur de parsing CSV : {str(e)}")
        else:
            st.info("Les résultats apparaîtront ici après l'exécution de la requête")

# ==================== TRAITEMENT DE LA REQUÊTE ====================
if prompt:
    # Effacer les résultats précédents immédiatement
    st.session_state.current_sql = ""
    st.session_state.current_csv = ""
    
    # Ajout immédiat du message utilisateur
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Marquer qu'on est en train de traiter
    st.session_state.processing = True
    st.session_state.pending_prompt = prompt
    
    # Ajout immédiat du message assistant avec indicateur de traitement
    st.session_state.messages.append({
        "role": "assistant",
        "content": "🔄 Traitement de votre requête...",
        "is_processing": True
    })
    
    # Rafraîchir pour afficher immédiatement les messages
    st.rerun()

# Traitement de la requête si une requête est en attente
if st.session_state.get("processing") and st.session_state.get("pending_prompt"):
    prompt_to_process = st.session_state.pending_prompt
    
    # Traitement de la requête
    result = st.session_state.agent.query(prompt_to_process)
    
    # Trouver l'index du message de traitement (dernier message assistant avec is_processing)
    processing_msg_index = None
    for i in range(len(st.session_state.messages) - 1, -1, -1):
        if (st.session_state.messages[i].get("role") == "assistant" and 
            st.session_state.messages[i].get("is_processing")):
            processing_msg_index = i
            break
    
    if processing_msg_index is not None:
        # === CAS 1 : SUCCÈS ===
        if result.get("success"):
            response_msg = f"✅ **Requête exécutée avec succès**\n\n"
            response_msg += f"**Explication :** {result.get('explanation', 'Requête traitée')}"
            
            st.session_state.messages[processing_msg_index] = {
                "role": "assistant",
                "content": response_msg,
                "is_processing": False
            }
            
            # Mise à jour SQL et CSV
            st.session_state.current_sql = result.get("sql", "")
            st.session_state.current_csv = result.get("csv_result", "")
        
        # === CAS 2 : CLARIFICATION NÉCESSAIRE ===
        elif result.get("needs_clarification"):
            clarification_msg = "⚠️ **Des précisions sont nécessaires :**\n\n"
            clarification_msg += result.get("partial_understanding", "") + "\n\n"
            clarification_msg += "**Questions :**\n\n"
            
            for q in result.get("follow_up_questions", []):
                clarification_msg += f"• **{q.get('question', '')}**\n"
                clarification_msg += f"  → {q.get('reason', '')}\n"
                
                suggestions = q.get("suggestions", [])
                if suggestions:
                    clarification_msg += f"  *Suggestions :* {', '.join(suggestions)}\n"
                clarification_msg += "\n"
            
            st.session_state.messages[processing_msg_index] = {
                "role": "assistant",
                "content": clarification_msg,
                "is_processing": False
            }
        
        # === CAS 3 : ERREUR ===
        else:
            error_msg = f"❌ **Erreur :** {result.get('error', 'Problème inconnu')}"
            st.session_state.messages[processing_msg_index] = {
                "role": "assistant",
                "content": error_msg,
                "is_processing": False
            }
    
    # Réinitialiser les flags de traitement
    st.session_state.processing = False
    st.session_state.pending_prompt = None
    
    # Rafraîchir pour afficher la réponse finale
    st.rerun()