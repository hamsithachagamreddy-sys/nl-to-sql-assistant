import streamlit as st

from sql_generator import generate_sql
from sql_validator import validate_sql
from query_executor import execute_sql


# ----------------------------------
# 1. PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Enterprise NL-to-SQL Assistant",
    layout="wide"
)


# ----------------------------------
# 2. APPLICATION HEADER
# ----------------------------------

st.title("Enterprise Natural Language-to-SQL AI Assistant")

st.write(
    "Ask business questions in plain English "
    "and get answers directly from your PostgreSQL database."
)

st.divider()


# ----------------------------------
# 3. USER INPUT
# ----------------------------------

question = st.text_area(
    "Enter your business question:",
    placeholder="Example: Find the top 5 employees with the highest salaries.",
    height=100
)


# ----------------------------------
# 4. EXECUTE BUTTON
# ----------------------------------

if st.button("Generate SQL & Execute", type="primary"):

    if not question.strip():

        st.warning("Please enter a business question.")

    else:

        try:

            # STEP 1: GENERATE SQL

            with st.spinner("Generating SQL using Gemini..."):

                sql_query = generate_sql(question)

            st.subheader("Generated SQL")

            st.code(sql_query, language="sql")


            # STEP 2: VALIDATE SQL

            with st.spinner("Validating SQL..."):

                is_valid, message = validate_sql(sql_query)

            if not is_valid:

                st.error(f"SQL validation failed: {message}")

            else:

                st.success("SQL validation successful!")


                # STEP 3: EXECUTE SQL

                with st.spinner("Executing database query..."):

                    results = execute_sql(sql_query)


                # STEP 4: DISPLAY RESULTS

                st.subheader("Query Results")

                if results:

                    headers = list(results[0].keys())

                    table_md = (
                        "| " + " | ".join(headers) + " |\n"
                    )

                    table_md += (
                        "| " + " | ".join(
                            ["---"] * len(headers)
                        ) + " |\n"
                    )

                    for row in results:

                        values = [
                            str(value)
                            .replace("|", "\\|")
                            .replace("\n", " ")
                            for value in row.values()
                        ]

                        table_md += (
                            "| " + " | ".join(values) + " |\n"
                        )

                    st.markdown(table_md)

                    st.success(
                        f"Query executed successfully! "
                        f"{len(results)} records returned."
                    )

                else:

                    st.info("No records found.")


        except Exception as error:

            st.error(f"An error occurred: {error}")
            