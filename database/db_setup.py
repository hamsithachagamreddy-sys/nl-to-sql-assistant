import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load environment variables
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing from .env")

# Create database connection
engine = create_engine(
    DATABASE_URL.replace("postgresql://", "postgresql+psycopg2://", 1)
)

# Locate schema.sql
BASE_DIR = Path(__file__).resolve().parent
SCHEMA_FILE = BASE_DIR / "schema.sql"

# Read and execute schema
with engine.begin() as connection:
    schema_sql = SCHEMA_FILE.read_text(encoding="utf-8")
    connection.exec_driver_sql(schema_sql)

print("Database tables created successfully!")

engine.dispose()