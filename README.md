# Natural Language to SQL Agent

A web app that converts natural language queries into SQL and executes them against BigQuery. The application supports multiple advertising platforms (Google Ads, Meta, DV360) and uses LangGraph with Anthropic Claude(for now) to intelligently handle ambiguous queries by requesting clarifications when needed.

## 🚀 Features

- **Natural Language to SQL Conversion**: Transform plain English/French questions into optimized BigQuery SQL queries
- **Multi-Platform Support**: Switch between Google Ads, Meta, and DV360 data schemas
- **Intelligent Clarification**: Automatically detects ambiguous queries and asks follow-up questions
- **BigQuery Integration**: Direct execution of SQL queries against Google BigQuery
- **Excel Export**: Download query results as Excel files
- **Conversation History**: Maintains context across multiple queries
- **Error Handling**: Graceful error handling with informative messages

## 📋 Prerequisites

- Python 3.8+
- Google Cloud Platform account with BigQuery access
- Anthropic API key
- BigQuery service account credentials (JSON file)

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd real
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install streamlit
   pip install langgraph
   pip install langchain-anthropic
   pip install langchain-community
   pip install google-cloud-bigquery
   pip install pandas
   pip install openpyxl
   pip install python-dotenv
   pip install pydantic
   ```

4. **Set up environment variables**

   Create a `.env` file in the project root:
   ```env
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   SERVICE_ACCOUNT_FILE=path/to/your/service-account-key.json
   ```

5. **Place your BigQuery service account JSON file**

   Ensure the service account file is accessible at the path specified in `SERVICE_ACCOUNT_FILE`, or place it in the project root as `your-service-account.json`.

## ⚙️ Configuration

The application uses three main configuration files:

- **`configs.py`**: Contains database schemas and column descriptions for:
  - Google Ads (GADS)
  - Meta (Facebook/Instagram)
  - DV360 (Display & Video 360)

You can modify these schemas to match your specific BigQuery dataset structure.

## 🎯 Usage

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

### Using the Interface

1. **Select Platform**: Use the dropdown menu in the top-right corner to choose between Google Ads, Meta, or DV360
2. **Ask Questions**: Type your question in natural language in the chat input at the bottom of the conversation panel
3. **View Results**: 
   - The generated SQL query appears in the "Requête SQL générée" section
   - Query results are displayed as a table in the "Résultats de la requête" section
4. **Download Results**: Click the "📥 Télécharger Excel" button to export results as an Excel file

### Example Queries

- "Show me the top 5 campaigns by spend in the last 30 days"
- "List all active Performance Max campaigns"
- "What are the conversion rates by device type?"
- "Find campaigns with CTR above 2%"

### Clarification Flow

When a query is ambiguous, the agent will:
1. Explain what it understood
2. Ask 1-3 specific follow-up questions
3. Provide suggested answers when possible
4. Wait for your clarification before generating SQL

## 📁 Project Structure

```
.
├── app.py                      # Streamlit web application
├── interface.py                # NLToSQLAgent class wrapper
├── graphe.py                   # LangGraph workflow definition
├── nodes.py                    # Workflow nodes (parse, analyze, execute, format)
├── state_agent.py              # AgentState TypedDict definition
├── utils.py                    # Pydantic models (SQLOutput, ClarificationNeeded)
├── tools_avalaible.py          # LangChain tools (SQL generation, BigQuery execution)
├── configs.py                  # Database schemas and column descriptions
├── main.py                     # CLI testing script
├── checkpoints.db              # SQLite database for conversation checkpoints
└── README.md                   # This file
```

## 🏗️ Architecture

The application uses a **LangGraph** workflow with the following nodes:

1. **`parse_input`**: Validates and initializes the input query
2. **`analyze_query`**: Uses Claude to determine if the query is clear or needs clarification
3. **`execute_bigquery`**: Executes the SQL query against BigQuery (if no clarification needed)
4. **`format_output`**: Formats the final output for display

The workflow uses conditional edges to route between clarification requests and SQL execution based on the analysis results.

## 🔧 Technologies Used

- **Streamlit**: Web application framework
- **LangGraph**: Workflow orchestration for AI agents
- **LangChain**: LLM integration framework
- **Anthropic Claude**: Large language model for query analysis
- **Google BigQuery**: Data warehouse for query execution
- **Pandas**: Data manipulation and CSV/Excel export
- **Pydantic**: Data validation and structured outputs
- **SQLite**: Conversation checkpoint storage

## 🔐 Security Notes

- Ensure your BigQuery service account has only the necessary permissions
- The application only executes SELECT queries (no DML/DDL operations)

## 🐛 Troubleshooting

### Common Issues

1. **"Erreur BigQuery"**: 
   - Check that your service account file path is correct
   - Verify the service account has BigQuery access
   - Ensure the project ID and dataset names are correct

2. **"Claude n'a appelé aucun outil"**:
   - Verify your Anthropic API key is set correctly
   - Check your API quota/limits

3. **Empty results**:
   - Verify your query matches the schema
   - Check that data exists in the specified tables
   - Review the generated SQL for correctness


