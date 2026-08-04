# Sales Analytics & Power BI Dashboard

And end-to-end sales analytics project demonstrating data generation, relational database management, SQL analysis, and interactive dashboard development using Python, SQLite, ODBC, and Microsoft Power BI.

## Project Overview

This project simulates a real-world sales analytics workflow, starting with programmatically generated sales data and ending with an interactive Power BI dashboard.

The project was built to strengthen practical skills in:

- Python data generation and manipulation
- Relational database concepts
- SQLite database management
- SQL querying and data analysis
- SQL JOIN operations
- ODBC database connectivity
- Power BI data modeling
- DAX measures
- Interactive dashboard development

## Project Architecture

1. Python - Generates the sample sales data
2. CSV Dataset - Loads & structures the data
3. SQLite Database - Contains the Customers, Products, and Sales tables which can be queried through SQL
4. ODBC Connection - Connects the SQLite database to Power BI
5. Power BI - Data Model, Relationships, DAX Measures, KPI Cards, Sales Trend Analysis, Regional Analysis, Category Analysis, and Interactive Slices leading to the Interactive Sales Dashboard itself.


## Technologies Used
1. Python - Data generation & manipulation
2. Pandas - DataFrame creation & data analysis
3. SQLite - Relational database storage
4. SQL - Data querying, aggregation, and JOIN operations
5. ODBC - Database connectivity between SQLite and Power BI
6. Microsoft Power BI - Data visualization & dashboard development
7. DAX - Dynamic business measures & KPI calculations
8. Git & GitHub - Version control & project management

## Database Structure
The project itself uses three primary relational tables:

1. Customers - contains customer information & regional assignments, as for the columns, these are:
    a. Customer ID - Unique customer identifier
    b. Customer Name - Customer name
    c. Region - Customer's assigned region

2. Products - contains product information & pricing, as for the columns, these are:
    a. Product ID - Unique product identifier
    b. Product Name - Product name
    c. Category - Product category
    d. Unit Price - Product unit price

3. Sales - Contains the individual sales transactions, as for the columns, these are:
    a. Order ID - Unique order identifier
    b. Date - Transaction date
    c. Customer ID - Associated customer
    d. Product ID - Associated product
    e. Quantity - Number of units sold
    f. Sales - Total sales amount

## SQL Analysis
The project also includes SQL queries for analyzing sales performance & demonstrating relational data operations wherein some examples of SQL concepts used include:

    1. SELECT statements
    2. Filtering with WHERE
    3. Aggregation using SUM and COUNT
    4. GROUP BY
    5. ORDER BY
    6. INNER JOIN
    7. Multi-table analysis

The SQL analysis combines transactional sales data with customer & product information to produce business-level insights.

## Power BI Dashboard
The Power BI dashboard provides an interactive overview of the sales performance wherein the key features of the dashboard are:

    1. Total Sales KPI
    2. Total Orders KPI
    3. Average Order Value KPI
    4. Monthly Sales Trend
    5. Sales by Region
    6. Sales by Product Category
    7. Top 5 Products
    8. Region filtering
    9. Category filtering
    10. Date-based analysis

The dashboard allows users to interactively filter the data and analyze how sales performance changes across different regions, categories, and time periods.

## DAX Measures
The dashboard uses DAX measures to create dynamic KPIs wherein some example measures include:

    1. Calculation of Total Sales
    2. Calculation of Total Orders
    3. Calculation of the Average Order Value

And these measures dynamically respond to the filters & slicers applied within the Power BI dashboard itself.

## Project Structure
The entire project itself consists of the following folders:

    1. data/ - contains the sales_data.csv file
    2. database/ - contains the sales.db
    3. scripts/ - contains the generate_data.py
    4. sql/ - contains the analysis.sql
    5. .gitignore
    6. README.md

## Key Learning Outcomes
Through this project, I was able to develop the practical experience of being able to build an end-to-end analytics workflow wherein some of the key skills I was able to demonstrate include:

    1. The generation & manipulation of structured data using Python & Pandas.
    2. The design & working with different relational database tables.
    3. Writing SQL queries for the analysis of transactional data.
    4. Joining data across multiple relational tables.
    5. Connecting a SQLite database to Power BI through ODBC.
    6. Building relationships between tables in Power BI.
    7. Creating reusable DAX measures for business KPIs.
    8. Developing interactive dashboards for business analysis.
    9. Using data visualization to communicate both sales performance & trends.

## Future Improvements
Potential future enhancements for the project includes:

    1. Adding a dedicated Date Dimension table
    2. Implementation of an advanced time intelligence calculations
    3. Adding month-over-month as well as year-over-year growth metrics
    4. Adding sales forecasting
    5. Expanding the dashboard itself with additional business KPIs
    6. Automation of the data refresh process
    7. Deployment of the dashboard through the Power BI service

## Disclaimer
This project uses programmatically generated sample data for educational & portfolio purposes wherein the dataset does not represent real customer or business information.
