import sqlite3
from pathlib import Path

import pandas as pd

# Define Project Paths

base_dir = (
    Path(__file__)
    .resolve()
    .parent.parent
)

data_dir = (
    base_dir
    / "data"
)

database_dir = (
    base_dir
    / "database"
)

database_dir.mkdir(
    parents=True,
    exist_ok = True
)

# Define File Paths

customers_path = (
    data_dir
    / "customers.csv"
)

products_path = (
    data_dir
    / "products.csv"
)

sales_path = (
    data_dir
    / "sales.csv"
)

database_path = (
    database_dir
    / "sales.db"
)

# Load CSV Files

customers_df = pd.read_csv(
    customers_path
)

products_df = pd.read_csv(
    products_path
)

sales_df = pd.read_csv(
    sales_path
)

# Connect to SQLite Database

connection = sqlite3.connect(
    database_path
)

# Load Data into SQLite

customers_df.to_sql(
    "customers",
    connection,
    if_exists="replace",
    index=False
)

products_df.to_sql(
    "products",
    connection,
    if_exists="replace",
    index=False
)

sales_df.to_sql(
    "sales",
    connection,
    if_exists="replace",
    index=False
)

# Verify Tables

tables = pd.read_sql_query(
    """
    SELECT name
    FROM sqlite_master
    WHERE type = 'table';
    """,
    connection
)

print(
    "\nTables in database:"
)

print(
    tables
)

# Display Row Counts

for table_name in [
    "customers",
    "products",
    "sales",
]:
    result = pd.read_sql_query(
        f"""
        SELECT COUNT(*) AS row_count
        FROM {table_name};
        """,
        connection
    )

    print(
        f"\n{table_name}:"
    )

    print(
        result
    )

# Close Connection

connection.close()

print(
    f"\nDatabase successfully updated:"
    f"\n{database_path}"
)