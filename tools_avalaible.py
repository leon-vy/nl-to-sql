from langchain_core.tools import tool
from utils import SQLOutput, ClarificationNeeded
from langchain_community.utilities.sql_database import SQLDatabase
from google.cloud import bigquery
from google.oauth2 import service_account
import os
from dotenv import load_dotenv
load_dotenv()

@tool
def generate_sql(output: SQLOutput):
    """Génère une requête SQL quand tout est clair"""
    pass

@tool
def request_clarification(output: ClarificationNeeded):
    """Demande des clarifications quand il manque des infos"""
    pass


SERVICE_ACCOUNT_FILE = os.getenv("SERVICE_ACCOUNT_FILE")

credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE,
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)

db_uri = f"bigquery://b2p-mds/prod_marts?credentials_path={SERVICE_ACCOUNT_FILE}"
db = SQLDatabase.from_uri(db_uri)

client = bigquery.Client(credentials=credentials, project="b2p-mds")


@tool
def execute_bigquery_sql(sql: str) -> str:
    """Exécute une requête SELECT sur BigQuery et retourne un CSV."""
    try:
        query_job = client.query(sql)
        df = query_job.to_dataframe()
        
        if df.empty:
            return "Aucun résultat."
        return df.to_csv(index=False)
    except Exception as e:
        return f"Erreur BigQuery : {str(e)}"

# if __name__ == "__main__":
#     test_sql = """
#     SELECT * 
#     FROM `b2p-mds.prod_marts.dim_gads_campaigns` 
#     WHERE campaign_type = 'PERFORMANCE_MAX' 
#     AND campaign_status = 'ENABLED'
#     """
    
#     result = execute_bigquery_sql.invoke({"sql": test_sql})
#     print("Test result:", result)

