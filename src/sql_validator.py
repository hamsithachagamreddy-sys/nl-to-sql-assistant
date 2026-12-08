import sqlglot
from sqlglot import exp
from sqlglot.errors import ParseError


def validate_sql(query):

    # 1. Check empty query

    if not query or not query.strip():
        return False, "SQL query is empty."

    try:

        # 2. Parse SQL using PostgreSQL dialect

        statements = sqlglot.parse(
            query,
            read="postgres"
        )

        # 3. Reject empty or multiple statements

        statements = [
            statement
            for statement in statements
            if statement is not None
        ]

        if len(statements) != 1:
            return False, "Only one SQL statement is allowed."

        parsed_query = statements[0]

        # 4. Allow only SELECT and read-only set operations

        allowed_types = (
            exp.Select,
            exp.Union,
            exp.Intersect,
            exp.Except,
        )

        if not isinstance(parsed_query, allowed_types):
            return False, "Only SELECT queries are allowed."

        # 5. Block dangerous SQL operations

        forbidden_operations = {
            "insert",
            "update",
            "delete",
            "create",
            "drop",
            "alter",
            "truncate",
            "merge",
            "command",
            "grant",
            "revoke",
            "copy",
            "transaction",
            "set",
            "use",
        }

        for node in parsed_query.walk():

            if node.key.lower() in forbidden_operations:
                return False, (
                    f"Forbidden SQL operation detected: {node.key}"
                )

        # 6. Block SELECT INTO

        for node in parsed_query.walk():

            if isinstance(node, exp.Select):

                if node.args.get("into") is not None:
                    return False, "SELECT INTO is not allowed."

        # 7. Block potentially dangerous PostgreSQL functions

        forbidden_functions = {
            "pg_sleep",
            "pg_read_file",
            "pg_read_binary_file",
            "pg_ls_dir",
            "pg_stat_file",
            "lo_import",
            "lo_export",
            "dblink",
        }

        for node in parsed_query.walk():

            if isinstance(node, exp.Anonymous):

                function_name = str(node.this).lower()

            elif isinstance(node, exp.Func):

                function_name = node.sql_name().lower()

            else:
                continue

            if function_name in forbidden_functions:
                return False, (
                    f"Restricted SQL function detected: "
                    f"{function_name}"
                )

        return True, "SQL query passed security validation."

    except ParseError:
        return False, "Invalid SQL syntax."

    except Exception as error:
        return False, f"SQL validation error: {error}"


# ----------------------------------
# TESTING
# ----------------------------------

if __name__ == "__main__":

    test_queries = [

        "SELECT * FROM employees;",

        "SELECT employee_name, salary FROM employees "
        "ORDER BY salary DESC LIMIT 5;",

        "SELECT department_id, AVG(salary) "
        "FROM employees GROUP BY department_id;",

        "DELETE FROM employees;",

        "DROP TABLE employees;",

        "UPDATE employees SET salary = 50000;",

        "SELECT * FROM employees; DROP TABLE employees;",

        "SELECT * INTO employee_backup FROM employees;",

        "SELECT pg_sleep(10);",

        "SELECT * FROM unknown_table;",

    ]

    for query in test_queries:

        is_valid, message = validate_sql(query)

        print("\nQuery:", query)
        print("Valid:", is_valid)
        print("Message:", message)
        print("-" * 60)