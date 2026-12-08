from google.genai import types

from gemini_client import client
from schema_reader import get_database_schema


def generate_sql(question):

    # Extract current database schema
    schema = get_database_schema()

    prompt = f"""
    You are an expert PostgreSQL query generator.

    Your task is to convert natural language questions
    into valid PostgreSQL SELECT queries.

    DATABASE SCHEMA:
    {schema}

    USER QUESTION:
    {question}

    RULES:
    1. Generate only PostgreSQL SELECT queries.
    2. Use only tables and columns present in the schema.
    3. Use correct JOIN conditions based on foreign keys.
    4. Never generate INSERT, UPDATE, DELETE, DROP,
       ALTER, TRUNCATE, or other modification statements.
    5. Do not invent table names or column names.
    6. Return only the SQL query.
    7. Do not include Markdown formatting or explanations.

    SQL QUERY:
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0
        )
    )

    return response.text.strip()


if __name__ == "__main__":

    question = "Find the top 5 employees with the highest salaries."

    sql_query = generate_sql(question)

    print("\nUSER QUESTION:")
    print(question)

    print("\nGENERATED SQL:")
    print(sql_query)