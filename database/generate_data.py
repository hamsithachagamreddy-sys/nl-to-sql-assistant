import os
import random

from dotenv import load_dotenv
from faker import Faker
from sqlalchemy import create_engine, text

# --------------------------------------------------
# 1. INITIALIZATION
# --------------------------------------------------

fake = Faker()
random.seed(42)
Faker.seed(42)

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing from .env")

database_url = DATABASE_URL.replace(
    "postgresql://",
    "postgresql+psycopg2://",
    1
)

engine = create_engine(
    database_url,
    connect_args={"connect_timeout": 30},
    pool_pre_ping=True,
    pool_recycle=300,
)

# --------------------------------------------------
# 2. DEPARTMENTS DATA
# --------------------------------------------------

departments = [
    ("Engineering", "Bangalore"),
    ("Sales", "Hyderabad"),
    ("Marketing", "Chennai"),
    ("Finance", "Mumbai"),
    ("Human Resources", "Delhi"),
    ("Operations", "Pune"),
    ("Customer Support", "Kochi"),
    ("Research and Development", "Bangalore"),
]

# --------------------------------------------------
# 3. EMPLOYEES DATA
# --------------------------------------------------

employees = []

for i in range(100):
    employees.append({
        "employee_name": fake.name(),
        "email": f"employee{i + 1}@enterprise.com",
        "department_id": random.randint(1, 8),
        "salary": round(random.uniform(25000, 150000), 2),
        "hire_date": fake.date_between(
            start_date="-8y",
            end_date="today"
        ),
    })

# --------------------------------------------------
# 4. PRODUCTS DATA
# --------------------------------------------------

categories = [
    "Electronics",
    "Furniture",
    "Office Supplies",
    "Software",
    "Accessories",
]

products = []

for i in range(100):
    products.append({
        "product_name": f"{fake.word().title()} {fake.word().title()}",
        "category": random.choice(categories),
        "unit_price": round(random.uniform(100, 50000), 2),
        "stock_quantity": random.randint(0, 500),
    })

# --------------------------------------------------
# 5. SALES ORDERS DATA
# --------------------------------------------------

sales_orders = []

for i in range(1000):

    product_id = random.randint(1, 100)
    quantity = random.randint(1, 20)

    sales_orders.append({
        "employee_id": random.randint(1, 100),
        "product_id": product_id,
        "quantity": quantity,
        "total_amount": 0,
        "order_date": fake.date_between(
            start_date="-2y",
            end_date="today"
        ),
        "order_status": random.choice([
            "Completed",
            "Pending",
            "Cancelled",
            "Shipped"
        ]),
    })

# --------------------------------------------------
# 6. INSERT DATA INTO DATABASE
# --------------------------------------------------

try:

    with engine.begin() as connection:

        # ------------------------------------------
        # INSERT DEPARTMENTS
        # ------------------------------------------

        existing_departments = connection.execute(
            text("SELECT COUNT(*) FROM departments")
        ).scalar_one()

        if existing_departments == 0:

            connection.execute(
                text("""
                    INSERT INTO departments
                    (department_name, location)
                    VALUES
                    (:department_name, :location)
                """),
                [
                    {
                        "department_name": name,
                        "location": location
                    }
                    for name, location in departments
                ],
            )

            print("8 departments inserted successfully!")

        # ------------------------------------------
        # INSERT EMPLOYEES
        # ------------------------------------------

        existing_employees = connection.execute(
            text("SELECT COUNT(*) FROM employees")
        ).scalar_one()

        if existing_employees == 0:

            department_ids = [
                row[0]
                for row in connection.execute(
                    text("SELECT department_id FROM departments")
                ).all()
            ]

            for employee in employees:
                employee["department_id"] = random.choice(
                    department_ids
                )

            connection.execute(
                text("""
                    INSERT INTO employees
                    (
                        employee_name,
                        email,
                        department_id,
                        salary,
                        hire_date
                    )
                    VALUES
                    (
                        :employee_name,
                        :email,
                        :department_id,
                        :salary,
                        :hire_date
                    )
                """),
                employees,
            )

            print("100 employees inserted successfully!")

        # ------------------------------------------
        # INSERT PRODUCTS
        # ------------------------------------------

        existing_products = connection.execute(
            text("SELECT COUNT(*) FROM products")
        ).scalar_one()

        if existing_products == 0:

            connection.execute(
                text("""
                    INSERT INTO products
                    (
                        product_name,
                        category,
                        unit_price,
                        stock_quantity
                    )
                    VALUES
                    (
                        :product_name,
                        :category,
                        :unit_price,
                        :stock_quantity
                    )
                """),
                products,
            )

            print("100 products inserted successfully!")

        # ------------------------------------------
        # INSERT SALES ORDERS
        # ------------------------------------------

        existing_orders = connection.execute(
            text("SELECT COUNT(*) FROM sales_orders")
        ).scalar_one()

        if existing_orders == 0:

            employee_ids = [
                row[0]
                for row in connection.execute(
                    text("SELECT employee_id FROM employees")
                ).all()
            ]

            product_prices = dict(
                connection.execute(
                    text("""
                        SELECT product_id, unit_price
                        FROM products
                    """)
                ).all()
            )

            product_ids = list(product_prices.keys())

            for order in sales_orders:

                order["employee_id"] = random.choice(employee_ids)

                order["product_id"] = random.choice(product_ids)

                order["total_amount"] = round(
                    float(product_prices[order["product_id"]])
                    * order["quantity"],
                    2
                )

            insert_query = text("""
                INSERT INTO sales_orders
                (
                    employee_id,
                    product_id,
                    quantity,
                    total_amount,
                    order_date,
                    order_status
                )
                VALUES
                (
                    :employee_id,
                    :product_id,
                    :quantity,
                    :total_amount,
                    :order_date,
                    :order_status
                )
            """)

            for start in range(0, len(sales_orders), 100):

                batch = sales_orders[start:start + 100]

                connection.execute(
                    insert_query,
                    batch
                )

                print(
                    f"Inserted {min(start + 100, 1000)}/1000 sales orders"
                )

    print("\nEnterprise data inserted successfully!")

except Exception as error:

    print("\nError inserting data:")
    print(error)
    raise

finally:
    engine.dispose()