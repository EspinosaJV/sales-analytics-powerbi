import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd


# =========================================
# Configuration
# =========================================

NUM_ROWS = 300

START_DATE = datetime(2026, 1, 1)
END_DATE = datetime(2026, 7, 29)

DATE_RANGE = (
    END_DATE - START_DATE
).days


# =========================================
# Customer Master Data
# =========================================

CUSTOMERS = [
    {
        "customer_id": "C001",
        "customer_name": "Customer 001",
        "region": "North",
    },
    {
        "customer_id": "C002",
        "customer_name": "Customer 002",
        "region": "South",
    },
    {
        "customer_id": "C003",
        "customer_name": "Customer 003",
        "region": "East",
    },
    {
        "customer_id": "C004",
        "customer_name": "Customer 004",
        "region": "West",
    },
    {
        "customer_id": "C005",
        "customer_name": "Customer 005",
        "region": "North",
    },
    {
        "customer_id": "C006",
        "customer_name": "Customer 006",
        "region": "South",
    },
    {
        "customer_id": "C007",
        "customer_name": "Customer 007",
        "region": "East",
    },
    {
        "customer_id": "C008",
        "customer_name": "Customer 008",
        "region": "West",
    },
    {
        "customer_id": "C009",
        "customer_name": "Customer 009",
        "region": "North",
    },
    {
        "customer_id": "C010",
        "customer_name": "Customer 010",
        "region": "South",
    },
    {
        "customer_id": "C011",
        "customer_name": "Customer 011",
        "region": "East",
    },
    {
        "customer_id": "C012",
        "customer_name": "Customer 012",
        "region": "West",
    },
    {
        "customer_id": "C013",
        "customer_name": "Customer 013",
        "region": "North",
    },
    {
        "customer_id": "C014",
        "customer_name": "Customer 014",
        "region": "South",
    },
    {
        "customer_id": "C015",
        "customer_name": "Customer 015",
        "region": "East",
    },
    {
        "customer_id": "C016",
        "customer_name": "Customer 016",
        "region": "West",
    },
    {
        "customer_id": "C017",
        "customer_name": "Customer 017",
        "region": "North",
    },
    {
        "customer_id": "C018",
        "customer_name": "Customer 018",
        "region": "South",
    },
    {
        "customer_id": "C019",
        "customer_name": "Customer 019",
        "region": "East",
    },
    {
        "customer_id": "C020",
        "customer_name": "Customer 020",
        "region": "West",
    },
]


# =========================================
# Product Master Data
# =========================================

PRODUCTS = [
    {
        "product_id": "P001",
        "product_name": "Laptop",
        "category": "Electronics",
        "unit_price": 1200,
    },
    {
        "product_id": "P002",
        "product_name": "Monitor",
        "category": "Electronics",
        "unit_price": 350,
    },
    {
        "product_id": "P003",
        "product_name": "Keyboard",
        "category": "Electronics",
        "unit_price": 80,
    },
    {
        "product_id": "P004",
        "product_name": "Mouse",
        "category": "Electronics",
        "unit_price": 40,
    },
    {
        "product_id": "P005",
        "product_name": "Headphones",
        "category": "Electronics",
        "unit_price": 100,
    },
    {
        "product_id": "P006",
        "product_name": "Notebook",
        "category": "Office Supplies",
        "unit_price": 10,
    },
    {
        "product_id": "P007",
        "product_name": "Pen Set",
        "category": "Office Supplies",
        "unit_price": 15,
    },
    {
        "product_id": "P008",
        "product_name": "Desk Organizer",
        "category": "Office Supplies",
        "unit_price": 15,
    },
    {
        "product_id": "P009",
        "product_name": "Printer Paper",
        "category": "Office Supplies",
        "unit_price": 30,
    },
    {
        "product_id": "P010",
        "product_name": "Office Chair",
        "category": "Furniture",
        "unit_price": 250,
    },
    {
        "product_id": "P011",
        "product_name": "Desk",
        "category": "Furniture",
        "unit_price": 400,
    },
    {
        "product_id": "P012",
        "product_name": "Bookshelf",
        "category": "Furniture",
        "unit_price": 300,
    },
]


# =========================================
# Generate Sales Transactions
# =========================================

transactions = []

for _ in range(NUM_ROWS):

    # Randomly select a customer
    customer = random.choice(
        CUSTOMERS
    )

    # Randomly select a product
    product = random.choice(
        PRODUCTS
    )

    # Random quantity between 1 and 5
    quantity = random.randint(
        1,
        5
    )

    # Generate random transaction date
    random_days = random.randint(
        0,
        DATE_RANGE
    )

    transaction_date = (
        START_DATE
        + timedelta(
            days=random_days
        )
    )

    # Calculate total sales
    sales = (
        product["unit_price"]
        * quantity
    )

    # Add transaction
    transactions.append(
        {
            "Order ID": (
                f"ORD-{len(transactions) + 1:04d}"
            ),
            "Date": transaction_date.date(),
            "Customer ID": customer["customer_id"],
            "Product ID": product["product_id"],
            "Quantity": quantity,
            "Unit Price": product["unit_price"],
            "Sales": sales,
        }
    )


# =========================================
# Create DataFrames
# =========================================

sales_df = pd.DataFrame(
    transactions
)

customers_df = pd.DataFrame(
    CUSTOMERS
)

products_df = pd.DataFrame(
    PRODUCTS
)


# Sort sales by date
sales_df = sales_df.sort_values(
    by="Date"
).reset_index(
    drop=True
)


# =========================================
# Define Output Directory
# =========================================

base_dir = (
    Path(__file__)
    .resolve()
    .parent.parent
)

data_dir = (
    base_dir
    / "data"
)

data_dir.mkdir(
    parents=True,
    exist_ok=True
)


# =========================================
# Define Output Paths
# =========================================

sales_output_path = (
    data_dir
    / "sales.csv"
)

customers_output_path = (
    data_dir
    / "customers.csv"
)

products_output_path = (
    data_dir
    / "products.csv"
)


# =========================================
# Save CSV Files
# =========================================

sales_df.to_csv(
    sales_output_path,
    index=False
)

customers_df.to_csv(
    customers_output_path,
    index=False
)

products_df.to_csv(
    products_output_path,
    index=False
)


# =========================================
# Display Results
# =========================================

print(
    f"Successfully generated "
    f"{len(sales_df)} sales transactions."
)

print(
    f"\nSales data saved to:"
    f"\n{sales_output_path}"
)

print(
    f"\nCustomer data saved to:"
    f"\n{customers_output_path}"
)

print(
    f"\nProduct data saved to:"
    f"\n{products_output_path}"
)


print(
    "\nSales Dataset Preview:"
)

print(
    sales_df.head(10)
)


print(
    "\nSales by Product:"
)

print(
    sales_df
    .groupby("Product ID")["Sales"]
    .sum()
    .sort_values(
        ascending=False
    )
)


print(
    "\nTotal Sales:"
)

print(
    f"${sales_df['Sales'].sum():,.2f}"
)