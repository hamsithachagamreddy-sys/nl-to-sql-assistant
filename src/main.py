from sql_generator import generate_sql
from sql_validator import validate_sql
from query_executor import execute_sql


def run_assistant(question):

    print("\nGenerating SQL query...")

    # Step 1: Generate SQL using Gemini
    sql_query = generate_sql(question)

    print("\nGENERATED SQL:")
    print(sql_query)

    # Step 2: Validate generated SQL
    print("\nValidating SQL...")

    is_valid, message = validate_sql(sql_query)

    if not is_valid:
        raise ValueError(f"SQL validation failed: {message}")

    print("SQL validation successful!")

    # Step 3: Execute SQL against PostgreSQL
    print("\nExecuting SQL query...")

    results = execute_sql(sql_query)

    # Step 4: Display results
    print("\nQUERY RESULTS:")
    
    if results:
        for row in results:
            print(row)
    else:
        print("No records found.")

    print("\nQuery completed successfully!")


if __name__ == "__main__":

    print("=" * 50)
    print("ENTERPRISE NATURAL LANGUAGE-TO-SQL AI ASSISTANT")
    print("=" * 50)

    question = input("\nEnter your business question: ")

    try:
        run_assistant(question)

    except Exception as error:
        print("\nERROR:", error)