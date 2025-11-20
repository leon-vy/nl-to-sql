# Natural Language to SQL Agent

A web app that converts natural language queries into SQL and executes them against BigQuery. The application supports multiple advertising platforms (Google Ads, Meta, DV360) and uses LangGraph with Google Gemini Flash to intelligently handle ambiguous queries by requesting clarifications when needed.

## 🚀 Features

- **Natural Language to SQL Conversion**: Transform plain English/French questions into optimized BigQuery SQL queries
- **Multi-Platform Support**: Switch between Google Ads, Meta, and DV360 data schemas
- **Intelligent Clarification**: Automatically detects ambiguous queries and asks follow-up questions
- **BigQuery Integration**: Direct execution of SQL queries against Google BigQuery
- **Excel Export**: Download query results as Excel files
- **Conversation History**: Maintains context across multiple queries
- **Error Handling**: Graceful error handling with informative messages
- **Docker Support**: Containerized deployment with docker-compose

## 📋 Prerequisites

- Python 3.10+ (or Docker)
- Google Cloud Platform account with BigQuery access
- Google Gemini API key (from [Google AI Studio](https://aistudio.google.com/))
- BigQuery service account credentials (JSON file)

## 🛠️ Installation

### Option 1: Using uv (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd nl-to-sql
   ```

2. **Install dependencies using uv**
   ```bash
   uv sync
   ```

3. **Set up environment variables**

   Create a `.env` file in the project root:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   SERVICE_ACCOUNT_FILE=credentials.json
   ```

4. **Place your BigQuery service account JSON file**

   Ensure the service account file is named `credentials.json` and placed in the project root, or update the path in `.env`.

5. **Run the application**
   ```bash
   uv run streamlit run app.py
   ```

### Option 2: Using Docker (Recommended for Production)

1. **Set up environment variables**

   Create a `.env` file in the project root:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   SERVICE_ACCOUNT_FILE=credentials.json
   ```

2. **Place your BigQuery service account JSON file**

   Ensure `credentials.json` is in the project root.

3. **Build and run with docker-compose**
   ```bash
   docker-compose up --build
   ```

   Or run in detached mode:
   ```bash
   docker-compose up -d --build
   ```

4. **Access the application**

   Open `http://localhost:8501` in your browser.

5. **Stop the application**
   ```bash
   docker-compose down
   ```

### Option 3: Traditional pip Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd nl-to-sql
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
   pip install langgraph-checkpoint-sqlite
   pip install langchain-google-genai
   pip install langchain-community
   pip install google-cloud-bigquery
   pip install sqlalchemy-bigquery
   pip install db-dtypes
   pip install pandas
   pip install openpyxl
   pip install python-dotenv
   pip install pydantic
   ```

4. **Set up environment variables**

   Create a `.env` file in the project root:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   SERVICE_ACCOUNT_FILE=credentials.json
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

## ⚙️ Configuration

The application uses three main configuration files:

- **`configs.py`**: Contains database schemas and column descriptions for:
  - Google Ads (GADS)
  - Meta (Facebook/Instagram)
  - DV360 (Display & Video 360)

You can modify these schemas to match your specific BigQuery dataset structure.

## 🎯 Usage

### Running the Application

**With uv:**
```bash
uv run streamlit run app.py
```

**With Docker:**
```bash
docker-compose up
```

**With pip:**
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
├── graph.py                    # LangGraph workflow definition
├── nodes.py                    # Workflow nodes (parse, analyze, execute, format)
├── state_agent.py             # AgentState TypedDict definition
├── utils.py                    # Pydantic models (SQLOutput, ClarificationNeeded)
├── tools_avalaible.py          # LangChain tools (SQL generation, BigQuery execution)
├── configs.py                  # Database schemas and column descriptions
├── main.py                     # CLI testing script
├── pyproject.toml              # Project dependencies (uv)
├── uv.lock                     # Locked dependencies (uv)
├── Dockerfile                  # Docker configuration
├── docker-compose.yml          # Docker Compose configuration
├── .dockerignore               # Docker ignore patterns
├── checkpoints.db              # SQLite database for conversation checkpoints
└── README.md                   # This file
```

## 🏗️ Architecture

The application uses a **LangGraph** workflow with the following nodes:

1. **`parse_input`**: Validates and initializes the input query
2. **`analyze_query`**: Uses Google Gemini Flash to determine if the query is clear or needs clarification
3. **`execute_bigquery`**: Executes the SQL query against BigQuery (if no clarification needed)
4. **`format_output`**: Formats the final output for display

The workflow uses conditional edges to route between clarification requests and SQL execution based on the analysis results.

## 🔧 Technologies Used

- **Streamlit**: Web application framework
- **LangGraph**: Workflow orchestration for AI agents
- **LangChain**: LLM integration framework
- **Google Gemini Flash Latest**: Large language model for query analysis
- **Google BigQuery**: Data warehouse for query execution
- **Pandas**: Data manipulation and CSV/Excel export
- **Pydantic**: Data validation and structured outputs
- **SQLite**: Conversation checkpoint storage
- **uv**: Fast Python package manager
- **Docker**: Containerization for deployment

## 🔐 Security Notes

- Ensure your BigQuery service account has only the necessary permissions
- The application only executes SELECT queries (no DML/DDL operations)
- Keep your `.env` file and `credentials.json` secure and never commit them to version control
- Use environment variables for sensitive data in production

## 🐛 Troubleshooting

### Common Issues

1. **"Erreur BigQuery"**: 
   - Check that your service account file path is correct
   - Verify the service account has BigQuery access
   - Ensure the project ID and dataset names are correct
   - Make sure `db-dtypes` package is installed

2. **"Gemini n'a appelé aucun outil"**:
   - Verify your Google API key is set correctly in `.env`
   - Check your API quota/limits on Google AI Studio
   - Ensure `GOOGLE_API_KEY` (not `ANTHROPIC_API_KEY`) is in your `.env` file

3. **Empty results**:
   - Verify your query matches the schema
   - Check that data exists in the specified tables
   - Review the generated SQL for correctness

4. **Docker issues**:
   - Ensure Docker and docker-compose are installed
   - Check that `.env` file exists and has correct values
   - Verify `credentials.json` exists if using BigQuery
   - Check container logs: `docker-compose logs`

5. **Module not found errors**:
   - Run `uv sync` to ensure all dependencies are installed
   - Verify Python version is 3.10 or higher
   - Check that you're using the correct virtual environment

## 📝 Getting API Keys

### Google Gemini API Key

1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Click "Get API Key" and create a new key
4. Copy the key and add it to your `.env` file as `GOOGLE_API_KEY`

### BigQuery Service Account

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the BigQuery API
4. Create a service account with BigQuery permissions
5. Download the JSON key file
6. Save it as `credentials.json` in the project root

## 🚀 Deployment

### Docker Deployment

The application is ready for containerized deployment:

```bash
# Build and run
docker-compose up --build -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

### Production Considerations

- Use environment variables for all sensitive data
- Set up proper logging and monitoring
- Configure reverse proxy (nginx/traefik) for HTTPS
- Use Docker secrets or a secrets manager for credentials
- Set up health checks and auto-restart policies
- Consider using a managed database for checkpoints in production
