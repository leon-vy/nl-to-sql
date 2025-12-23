from .gads_config import SCHEMA_GADS, GADS_COLUMNS_DESCRIPTION
from .meta_config import SCHEMA_META, META_COLUMNS_DESCRIPTION
from .dv360_config import SCHEMA_DV360, DV360_COLUMNS_DESCRIPTION
from .bigquery_config import BIGQUERY_PROJECT, BIGQUERY_DATASET, BIGQUERY_SCOPES
from dotenv import load_dotenv
import os
from google.oauth2 import service_account

load_dotenv()

__all__ = [
    "SCHEMA_GADS",
    "GADS_COLUMNS_DESCRIPTION",
    "SCHEMA_META",
    "META_COLUMNS_DESCRIPTION",
    "SCHEMA_DV360",
    "DV360_COLUMNS_DESCRIPTION",
    "BIGQUERY_PROJECT",
    "BIGQUERY_DATASET",
    "BIGQUERY_SCOPES",
]

SERVICE_ACCOUNT_FILE = os.getenv("SERVICE_ACCOUNT_FILE")

credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE,
    scopes=BIGQUERY_SCOPES
)

db_uri = f"bigquery://{BIGQUERY_PROJECT}/{BIGQUERY_DATASET}?credentials_path={SERVICE_ACCOUNT_FILE}"