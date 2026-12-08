import os
import streamlit as st

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

from sql_validator import validate_sql

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL_READONLY")

if not DATABASE_URL:
    DATABASE_URL = st.secrets.get("DATABASE_URL_READONLY")

if not DATABASE_URL:
    raise ValueError(
        "DATABASE_URL_READONLY is missing"
    )

database_url = DATABASE_URL.replace(
    "postgresql://",
    "postgresql+psycopg2://",
    1
)

engine = create_engine(
    database_url,
    connect_args={"connect_timeout": 30},
    pool_pre_ping=True,
    pool_recycle=300
)


def execute_sql(query):

    # Step 1: Validate SQL

    is_valid, message = validate_sql(query)

    if not is_valid:
        raise ValueError(
            f"SQL validation failed: {message}"
        )

    # Step 2: Execute using read-only connection

    with engine.connect() as connection:

        with connection.begin():

            connection.exec_driver_sql(
                "SET TRANSACTION READ ONLY"
            )

            result = connection.execute(text(query))

            rows = result.mappings().all()

            data = [
                dict(row)
                for row in rows
            ]

    return data


# ----------------------------------
# TESTING
# ----------------------------------

if __name__ == "__main__":

    test_query = """
        SELECT employee_name, salary
        FROM employees
        ORDER BY salary DESC
        LIMIT 5;
    """

    try:

        result = execute_sql(test_query)

        print("\nQUERY EXECUTED SUCCESSFULLY!")

        print("\nQUERY RESULTS:")

        for row in result:
            print(row)

    except Exception as error:

        print("\nERROR:", error)

    finally:

        engine.dispose()