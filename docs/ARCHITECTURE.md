# Architecture Technique

## Vue d'ensemble

L'agent NL-to-SQL suit une architecture modulaire basée sur LangGraph pour orchestrer le workflow de conversion.

## Composants principaux

### 1. Core (`src/nl_to_sql/core/`)

- **models.py** : Modèles Pydantic pour outputs structurés
  - `SQLOutput` : Requête SQL générée
  - `ClarificationNeeded` : Besoin de clarification
  - `FollowUpQuestion` : Questions de suivi

- **state.py** : Définition de `AgentState` (TypedDict)

### 2. Agents (`src/nl_to_sql/agents/`)

- **nodes.py** : Nœuds du workflow LangGraph
  - `parse_input` : Validation input
  - `analyze_query` : Analyse NL + génération SQL
  - `execute_bigquery` : Exécution requête
  - `format_output` : Formatage résultat

- **graph.py** : Définition du workflow LangGraph
- **interface.py** : Interface principale `NLToSQLAgent`

### 3. Tools (`src/nl_to_sql/tools/`)

- **bigquery.py** : Outils LangChain
  - `execute_bigquery_sql` : Exécution SQL
  - `generate_sql` : Tool pour génération SQL
  - `request_clarification` : Tool pour clarification

### 4. Utils (`src/nl_to_sql/utils/`)

- **security.py** : Validation SQL sécurisée
- **logger.py** : Configuration logging

### 5. Config (`src/nl_to_sql/config/`)

- **settings.py** : Configuration application
- **platform_configs.py** : Schémas plateformes

## Flux de données

```
User Input (NL)
    ↓
parse_input (validation)
    ↓
analyze_query (LLM + tools)
    ├─→ Clarification → END
    └─→ SQL Generated
        ↓
execute_bigquery (BigQuery)
    ↓
format_output
    ↓
Response (SQL + CSV)
```

## Sécurité

- Validation SQL avant exécution
- SELECT only (pas de DML/DDL)
- LIMIT automatique
- Patterns interdits détectés

