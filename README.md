# Enterprise Natural Language-to-SQL AI Assistant

An AI-powered application that converts natural-language business questions into PostgreSQL queries using Google Gemini and executes them against a Neon PostgreSQL database.

The application enables users to retrieve business insights without manually writing SQL queries.

## 🚀 Project Overview

The Enterprise Natural Language-to-SQL AI Assistant bridges the gap between business users and relational databases.

Users can ask questions in plain English, such as:

- Which department has the highest number of employees?
- Find the top 5 employees with the highest salaries.
- What is the total sales revenue for each month?
- Which product categories generate the highest revenue?

The system dynamically retrieves database metadata, generates SQL queries using Gemini, validates the queries for security, and executes approved queries against PostgreSQL.

## ✨ Key Features

- **Natural Language Processing:** Converts business questions into SQL using Google Gemini.
- **Dynamic Schema Extraction:** Automatically retrieves database tables, columns, primary keys, and foreign-key relationships.
- **AI-Powered SQL Generation:** Generates PostgreSQL queries based on the actual database schema.
- **SQL Security Validation:** Uses SQLGlot to validate query syntax and block unsafe SQL operations.
- **Read-Only Database Access:** Uses a dedicated PostgreSQL read-only role and read-only transactions.
- **Live Query Execution:** Executes validated SQL queries against Neon PostgreSQL.
- **Interactive Dashboard:** Displays generated SQL and query results through Streamlit.
- **Error Handling:** Handles invalid input, SQL validation failures, and database execution errors.

## 🏗️ System Architecture

```text
       User
        |
        v
  Business Question
        |
        v
   Streamlit UI
        |
        v
   Gemini API
        |
        v
  SQL Generation
        |
        v
 Dynamic Schema Reader
        |
        v
   SQL Validator
     (SQLGlot)
        |
        v
  Read-Only Query Executor
        |
        v
 Neon PostgreSQL Database
        |
        v
   Query Results
        |
        v
   Streamlit UI
```

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Generative AI | Google Gemini API |
| Database | PostgreSQL |
| Database Hosting | Neon |
| Database Connectivity | SQLAlchemy, Psycopg2 |
| SQL Validation | SQLGlot |
| Frontend | Streamlit |
| Environment Management | Python-dotenv |
| Test Data Generation | Faker |
| Version Control | Git, GitHub |

## 📂 Project Structure

```text
nl-to-sql-assistant/
│
├── database/
│   ├── schema.sql
│   ├── db_setup.py
│   └── generate_data.py
│
├── src/
│   ├── app.py
│   ├── main.py
│   ├── gemini_client.py
│   ├── schema_reader.py
│   ├── sql_generator.py
│   ├── sql_validator.py
│   └── query_executor.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 🗄️ Database Design

The application uses a PostgreSQL database containing four relational tables.

| Table | Description |
|---|---|
| departments | Stores department information |
| employees | Stores employee details and salary information |
| products | Stores product details, categories, and stock |
| sales_orders | Stores sales transactions and order information |

### Database Relationships

- One department can have multiple employees.
- One employee can generate multiple sales orders.
- One product can appear in multiple sales orders.

### Dataset

The database contains 1,208 generated records:

| Table | Records |
|---|---:|
| Departments | 8 |
| Employees | 100 |
| Products | 100 |
| Sales Orders | 1,000 |
| **Total** | **1,208** |

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/nl-to-sql-assistant.git
```

```bash
cd nl-to-sql-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Add the following credentials:

```env
GEMINI_API_KEY=your_gemini_api_key

DATABASE_URL=your_neon_admin_connection_string

DATABASE_URL_READONLY=your_neon_readonly_connection_string
```

Replace the placeholders with your own credentials.

**Important:** Never upload your `.env` file or expose API keys and database passwords publicly.

### 5. Set Up the Database

Configure your Neon PostgreSQL database and execute:

```powershell
python database/db_setup.py
```

This creates the required database tables.

### 6. Generate Sample Data

```powershell
python database/generate_data.py
```

This populates the database with sample departments, employees, products, and sales orders.

### 7. Run the Application

Start the Streamlit application:

```powershell
python -m streamlit run src/app.py
```

Open the local application in your browser at:

```text
http://localhost:8501
```

## 🔐 Security Implementation

Security is an important part of this project.

The application implements multiple layers of protection:

1. **SQLGlot Validation:** Parses generated SQL and rejects unsupported or unsafe statements.
2. **SELECT-Only Execution:** Allows only SELECT queries and supported read-only set operations.
3. **Restricted SQL Operations:** Blocks operations such as INSERT, UPDATE, DELETE, DROP, ALTER, and TRUNCATE.
4. **Restricted Functions:** Blocks selected potentially dangerous PostgreSQL functions.
5. **Read-Only Database Role:** Uses a dedicated Neon PostgreSQL role with SELECT permissions.
6. **Read-Only Transactions:** Executes queries within PostgreSQL read-only transactions.
7. **Environment Variables:** Stores API keys and database credentials outside the source code.

## 🧪 Testing

The application was tested with different business questions involving:

- Filtering and sorting.
- Aggregate functions such as COUNT, SUM, and AVG.
- GROUP BY and ORDER BY.
- Multiple-table JOIN operations.
- Date-based aggregation.
- Top-N queries.
- Empty user input.
- Invalid SQL syntax.
- Unsafe SQL statements.

Ten functional test scenarios were completed successfully.

## 🎯 Learning Outcomes

This project demonstrates practical experience in:

- Generative AI integration.
- Natural Language-to-SQL systems.
- Relational database design.
- Dynamic database schema inspection.
- SQL parsing and validation.
- Secure database connectivity.
- Python application development.
- Interactive application development using Streamlit.

## 🔮 Future Enhancements

Potential improvements include:

- Query execution history.
- Advanced data visualizations.
- Multi-database support.
- Conversational follow-up questions.
- Query optimization and performance monitoring.
- User authentication and access control.

## 👩‍💻 Author

**Hamsitha Chagamreddy**

Final-Year B.Tech Student | Aspiring AI & Data Professional

GitHub: https://github.com/hamsithachagamreddy-sys

---

⭐ If you find this project interesting, consider giving the repository a star.