# SQL + Python Reporting Project

## Project Overview

This project focuses on generating business reports by combining SQL and Python.

The objective is to build a reporting system that retrieves business data from a relational database using SQL queries, processes the results using Python and Pandas, and presents meaningful business insights through data analysis and visualizations.

The project simulates a real-world business reporting workflow involving customers, orders, and products.

## Technologies Used

- SQL
- Python
- SQLite
- Pandas
- Matplotlib
- Visual Studio Code

## Database Design

A relational SQLite database is created with the following three tables:

### 1. Customers

Stores customer-related information.

| Column | Description |
|---|---|
| CustomerID | Unique customer identifier (Primary Key) |
| Name | Customer name |
| City | Customer location |

### 2. Products

Stores product-related information.

| Column | Description |
|---|---|
| ProductID | Unique product identifier (Primary Key) |
| ProductName | Name of the product |
| Price | Product price |

### 3. Orders

Stores customer purchase and order information.

| Column | Description |
|---|---|
| OrderID | Unique order identifier (Primary Key) |
| CustomerID | References Customers table |
| ProductID | References Products table |
| Quantity | Number of units purchased |
| OrderDate | Date of purchase |

**Relationships:**

- Customers and Orders are connected through CustomerID.
- Products and Orders are connected through ProductID.
- Orders contains foreign keys that establish relationships between the tables.

## SQL Analysis

SQL queries are used to retrieve and analyze business information from the database.

The planned business reports include:

1. **Top Customers:** Identify customers based on their total spending.
2. **Monthly Revenue:** Analyze revenue trends across different months.
3. **Best-Selling Products:** Identify products with the highest sales quantities.
4. **Average Order Value:** Calculate the average monetary value of orders.

Additional SQL concepts practised include:

- SELECT statements
- WHERE conditions
- Aggregate functions
- GROUP BY
- ORDER BY
- INNER JOIN
- Primary Keys and Foreign Keys

## Python Integration

Python is used to connect to the SQLite database and automate the reporting process.

Planned activities:

- Connect Python to the SQLite database using `sqlite3`.
- Execute SQL queries from Python.
- Retrieve query results.
- Load results into Pandas DataFrames.
- Perform additional analysis.
- Generate visualizations using Matplotlib.

## Data Visualization

The reporting system will include visualizations such as:

- Monthly Revenue Trends
- Top Customers by Spending
- Best-Selling Products
- Average Order Value

These visualizations will help communicate business performance and identify important trends.

## Business Insights

The final objective is to translate SQL query results and Python analysis into actionable business insights.

Examples include:

- Identifying high-value customers.
- Understanding monthly revenue patterns.
- Recognizing popular products.
- Evaluating customer purchasing behaviour.

## Project Structure

The project will be organized into the following structure:

```text
SQL-Python-Reporting-Project/
│
├── database/
│   └── sales.db
│
├── src/
│   ├── database_connection.py
│   ├── sql_queries.py
│   ├── data_analysis.py
│   └── visualizations.py
│
├── reports/
│
├── README.md
└── requirements.txt
```

*Note: The structure above represents the planned organization and can be adjusted as development progresses.*

## Key Learnings

Through this project, I aim to gain practical experience in:

- Designing relational databases.
- Understanding primary and foreign key relationships.
- Writing SQL queries involving multiple tables.
- Using JOINs and aggregate functions.
- Connecting Python with SQLite databases.
- Processing SQL query results using Pandas.
- Automating business reports.
- Creating visualizations and generating business insights.

## Project Status

**Status:** In Progress

**Current Focus:** SQL-based business reporting and database analysis.

