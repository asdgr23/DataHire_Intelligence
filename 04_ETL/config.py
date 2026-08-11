# config.py

import os
import pyodbc

from pathlib import Path
from dotenv import load_dotenv


# ==============================
# Cargar variables de entorno
# ==============================

load_dotenv()

# ==============================
# Rutas del proyecto
# ==============================

base_dir = Path(__file__).resolve().parent.parent

# ==============================
# RemoteOK API
# ==============================

REMOTE_OK_URL = "https://remoteok.com/api"


RAW_DATA_PATH = (
    base_dir
    / "data"
    / "raw"
    / "remoteok_jobs.json"
)

# ==============================
# SQL Server
# ==============================

DB_DRIVER = os.getenv(
    "DB_DRIVER",
    "ODBC Driver 17 for SQL Server"
)

DB_SERVER = os.getenv("DB_SERVER")

DB_DATABASE = os.getenv(
    "DB_DATABASE",
    "DataHire"
)


CONNECTION_STRING = (
    f"DRIVER={{{DB_DRIVER}}};"
    f"SERVER={DB_SERVER};"
    f"DATABASE={DB_DATABASE};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)
