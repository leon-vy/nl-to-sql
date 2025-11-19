import streamlit as st
import pandas as pd
from io import StringIO, BytesIO 
from interface import NLToSQLAgent
from configs import (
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
</style>
""", unsafe_allow_html=True)

# # Titre principal centré
# st.markdown('<h1 class="main-header">Natural Language → SQL → CSV 🔗</h1>', unsafe_allow_html=True)

# === MENU DÉROULANT EN HAUT À DROITE ===
# Initialiser la sélection dans session_state
if "selected_platform" not in st.session_state:
    st.session_state.selected_platform = "Google Ads"

# Créer des colonnes pour positionner le menu à droite
col_left, col_right = st.columns([5, 1])

with col_left:
    # Espace vide pour pousser le menu à droite
    st.write("")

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
            else:
                with st.chat_message("assistant", avatar="🤖"):
                    st.markdown(msg["content"])
    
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
    
    # Ajout du message utilisateur
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Traitement avec spinner
    with st.spinner("🔄 Analyse en cours..."):
        result = st.session_state.agent.query(prompt)
    
    # === CAS 1 : SUCCÈS ===
    if result.get("success"):
        # Message de succès dans le chat
        response_msg = f"✅ **Requête exécutée avec succès**\n\n"
        response_msg += f"**Explication :** {result.get('explanation', 'Requête traitée')}"
        
        st.session_state.messages.append({
            "role": "assistant",
            "content": response_msg
        })
        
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
        
        st.session_state.messages.append({
            "role": "assistant",
            "content": clarification_msg
        })
        
        # Pas de mise à jour SQL/CSV en mode clarification
    
    # === CAS 3 : ERREUR ===
    else:
        error_msg = f"❌ **Erreur :** {result.get('error', 'Problème inconnu')}"
        st.session_state.messages.append({
            "role": "assistant",
            "content": error_msg
        })
    
    # Rafraîchissement pour afficher les nouveaux messages
    st.rerun()