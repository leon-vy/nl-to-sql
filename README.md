# NL-to-SQL Agent

> Agent LangGraph intelligent pour convertir des questions en langage naturel en requêtes SQL sécurisées sur BigQuery

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-latest-green.svg)](https://langchain-ai.github.io/langgraph/)
[![BigQuery](https://img.shields.io/badge/BigQuery-Google-orange.svg)](https://cloud.google.com/bigquery)

## 📋 Table des matières

- [Vue d'ensemble](#vue-densemble)
- [Objectifs](#objectifs)
- [Architecture](#architecture)
- [Installation](#installation)
- [Configuration](#configuration)
- [Utilisation](#utilisation)
- [Sécurité](#sécurité)
- [Déploiement](#déploiement)
- [Structure du projet](#structure-du-projet)

## 🎯 Vue d'ensemble

**NL-to-SQL Agent** est un système intelligent qui permet aux équipes métiers d'interroger BigQuery en langage naturel, sans connaissance SQL. L'agent convertit automatiquement les questions en requêtes SQL sécurisées, exécute les requêtes et retourne les résultats dans un format exploitable.

### Différence avec Adam Performance Agent

- **Adam Performance Agent** : Agent vertical orienté analyse et recommandations
- **NL-to-SQL Agent** : Agent horizontal pour requête et exploration de données (extraction)

## 🎯 Objectifs

### Problématique

Forte dépendance actuelle aux data engineers pour les requêtes SQL, freinant :
- ⏱️ **Agilité** : Temps de réponse long (backlog data)
- 📊 **Time-to-insight** : Délai entre question et réponse
- 🎓 **Autonomie** : Besoin constant d'assistance technique

### Solution

Automatisation NL→SQL via un agent IA orchestré avec :
- ✅ Retour immédiat des résultats
- ✅ Autonomie des utilisateurs métiers
- ✅ Réduction du backlog data
- ✅ Amélioration de la culture data

### Gains attendus (KPI indicatifs)

- **Autonomie** : ↑ comptes actifs / mois, ↑ sessions self-service
- **Vitesse** : Temps médian question→résultat ÷X (ex: 10→2 min)
- **Qualité** : ↓ erreurs de requêtes, guardrails d'accès
- **Adoption** : Métriques à définir avec l'équipe

## 🏗️ Architecture

### Stack technique

- **Orchestration** : LangGraph (workflow stateful)
- **LLM** : Google Gemini (2.5 Pro / Flash / Sonnet 4.5)
- **Base de données** : Google BigQuery
- **Interface** : Streamlit (v1) / Next.js (v2 prévu)
- **API** : FastAPI (Cloud Run)
- **Containerisation** : Docker

### Workflow LangGraph

```
┌─────────────┐
│ parse_input │ → Validation et initialisation
└──────┬──────┘
       │
       ▼
┌──────────────┐
│analyze_query │ → Analyse NL + Génération SQL ou Clarification
└──────┬───────┘
       │
       ├─→ [Clarification] → END
       │
       └─→ [SQL généré] → execute_bigquery → format_output → END
```

### Nœuds de l'agent

1. **Intent & Constraints** : Interprétation NL, limites, top_k, LIMIT
2. **List Tables** : Découverte dynamique des tables (outil `sql_db_list_tables`)
3. **Get Schema** : Extraction schéma ciblé (outil `sql_db_schema`)
4. **Generate SQL** : Génération SELECT only avec LIMIT par défaut
5. **Validate SQL** : Filtre sécurité + policy SQL (guardrails)
6. **Execute** : Exécution via `sql_db_query`, gestion erreurs
7. **Return** : SQL + rows (paginated)

## 📦 Installation

### Prérequis

- Python 3.10+
- Service Account Google Cloud avec accès BigQuery
- Clé API Google Gemini

### Installation locale

```bash
# Cloner le repository
git clone <repository-url>
cd nl-to-sql

# Installer les dépendances avec uv
uv sync

# Ou avec pip
pip install -e .
```

### Variables d'environnement

Créer un fichier `.env` :

```env
GOOGLE_API_KEY=your_gemini_api_key
SERVICE_ACCOUNT_FILE=path/to/service_account.json
LLM_MODEL=gemini-flash-latest
LLM_TEMPERATURE=0.0
DEFAULT_SQL_LIMIT=200
CHECKPOINT_DB_PATH=checkpoints.db
```

## ⚙️ Configuration

### Configuration BigQuery

Modifier `configs/bigquery_config.py` :

```python
BIGQUERY_PROJECT = "b2p-mds"
BIGQUERY_DATASET = "prod_marts"
BIGQUERY_SCOPES = ["https://www.googleapis.com/auth/cloud-platform"]
```

### Schémas de plateformes

Les schémas sont définis dans :
- `configs/gads_config.py` : Google Ads
- `configs/meta_config.py` : Meta/Facebook
- `configs/dv360_config.py` : DV360

## 🚀 Utilisation

### Interface Streamlit

```bash
streamlit run app.py
```

L'interface permet :
- 💬 Chat conversationnel
- 📊 Affichage SQL généré
- 📈 Résultats en tableau paginé
- 📥 Export Excel/CSV

### API Python

```python
from src.nl_to_sql.agents.interface import NLToSQLAgent

agent = NLToSQLAgent()

# Requête simple
result = agent.query("Montre-moi les 5 dernières campagnes PERFORMANCE_MAX actives")

if result["success"]:
    print(f"SQL: {result['sql']}")
    print(f"Résultats: {result['csv_result']}")
else:
    if result.get("needs_clarification"):
        print("Questions:", result["follow_up_questions"])
    else:
        print("Erreur:", result["error"])
```

## 🔒 Sécurité

### Guardrails implémentés

1. **SELECT only** : Validation stricte, rejet DML/DDL
2. **Keywords interdits** : INSERT, UPDATE, DELETE, DROP, CREATE, etc.
3. **Patterns interdits** : Détection de requêtes multiples, injections
4. **LIMIT automatique** : Limite par défaut (200 lignes) pour éviter requêtes lourdes
5. **IAM BigQuery** : Rôles viewer/metadataViewer uniquement

### Validation SQL

```python
from src.nl_to_sql.utils.security import validate_sql_security

is_valid, error = validate_sql_security(sql_query)
if not is_valid:
    raise ValueError(error)
```

## 🐳 Déploiement

### Docker

```bash
docker build -t nl-to-sql .
docker run -p 8501:8501 --env-file .env nl-to-sql
```

### Docker Compose

```bash
docker-compose up -d
```

### Google Cloud Run

```bash
gcloud run deploy nl-to-sql \
  --source . \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated
```

## 📁 Structure du projet

```
nl-to-sql/
├── src/
│   └── nl_to_sql/
│       ├── core/              # Modèles et état
│       │   ├── models.py      # Pydantic models
│       │   └── state.py      # AgentState
│       ├── agents/            # Agents LangGraph
│       │   ├── nodes.py       # Nœuds du workflow
│       │   ├── graph.py       # Définition workflow
│       │   └── interface.py  # Interface principale
│       ├── tools/             # Outils LangChain
│       │   └── bigquery.py    # Exécution BigQuery
│       ├── utils/            # Utilitaires
│       │   ├── security.py   # Validation SQL
│       │   └── logger.py     # Logging
│       └── config/           # Configuration
│           ├── settings.py   # Settings app
│           └── platform_configs.py
├── configs/                  # Schémas plateformes
│   ├── gads_config.py
│   ├── meta_config.py
│   ├── dv360_config.py
│   └── bigquery_config.py
├── app.py                    # Interface Streamlit
├── tests/                    # Tests unitaires
├── docs/                     # Documentation
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── README.md
```

## 🧪 Tests

```bash
# Tests unitaires
pytest tests/

# Tests avec couverture
pytest --cov=src tests/
```

## 📊 Critères d'acceptation (v1)

- ✅ 95% des requêtes SELECT simples retournent un résultat valide < 8s (P95)
- ✅ 0 exécution de DML/DDL possible (tests d'intrusion)
- ✅ UI affiche SQL + résultats pour chaque tour
- ✅ Découverte schéma à la demande (sans pré-indexation lourde)
- ✅ AuthN/AuthZ opérationnelles (RBAC), logs conformes

## 🚧 Roadmap

### v1 (Actuel)
- ✅ NL→SQL SELECT only
- ✅ Interface Streamlit
- ✅ Guardrails sécurité
- ✅ Support multi-plateformes (GADS, Meta, DV360)

### v2 (Prévu)
- 🔄 Interface Next.js (chat temps réel)
- 🔄 API FastAPI sur Cloud Run
- 🔄 Découverte dynamique schéma
- 🔄 Caching résultats
- 🔄 Export vers Sheets/BI
- 🔄 Estimation coûts BigQuery

## 📝 Exemples de requêtes

### Requêtes simples

```
"Montre-moi les 5 dernières campagnes PERFORMANCE_MAX actives"
"Quels sont les campagnes de la plateforme facebook sur l'application mobile qui ont généré le plus d'impressions ?"
"Quelles campagnes sont les plus rentables par device ?"
```

### Requêtes avec agrégations

```
"Combien d'impressions par campagne sur les 30 derniers jours ?"
"Quel est le CTR moyen par plateforme ?"
```

## 🤝 Contribution

1. Fork le projet
2. Créer une branche (`git checkout -b feature/amazing-feature`)
3. Commit les changements (`git commit -m 'Add amazing feature'`)
4. Push vers la branche (`git push origin feature/amazing-feature`)
5. Ouvrir une Pull Request

---

**Note** : Ce projet est en développement actif.

