import os
import streamlit as st

from dotenv import load_dotenv
from sqlalchemy import create_engine, inspect

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL_READONLY")

if not DATABASE_URL:
    DATABASE_URL = st.secrets.get("DATABASE_URL_READONLY")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL_READONLY is missing")

database_url = DATABASE_URL.replace(
    "postgresql://",
    "postgresql+psycopg2://",
    1
)

engine = create_engine(
    database_url,
    connect_args={"connect_timeout": 30},
    pool_pre_ping=True
)


def get_database_schema():
    inspector = inspect(engine)
    schema_details = []
    tables = inspector.get_table_names()

    for table in tables:
        schema_details.append(f"\nTable: {table}")
        columns = inspector.get_columns(table)
        schema_details.append("Columns:")

        for column in columns:
            schema_details.append(
                f"- {column['name']} ({column['type']})"
            )

        primary_keys = inspector.get_pk_constraint(table)
        schema_details.append(
            f"Primary Key: {primary_keys['constrained_columns']}"
        )

        foreign_keys = inspector.get_foreign_keys(table)

        if foreign_keys:
            schema_details.append("Foreign Keys:")

            for fk in foreign_keys:
                schema_details.append(
                    f"- {fk['constrained_columns']} "
                    f"references {fk['referred_table']} "
                    f"({fk['referred_columns']})"
                )

    return "\n".join(schema_details)


if __name__ == "__main__":
    schema = get_database_schema()
    print("DATABASE SCHEMA")
    print("=" * 50)
    print(schema)
    engine.dispose()