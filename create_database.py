import sqlite3

# Connect to the database
conn = sqlite3.connect("C:/Users/Muskan Goyal/OneDrive/Python Projects/SQL + Python Reporting Project/database/sales.db")

# Create a cursor for executing SQL commands
cursor = conn.cursor()

# Creating the structure of table1: Customers
cursor.execute("""
CREATE TABLE IF NOT EXISTS Customers (
    CustomerID INTEGER PRIMARY KEY,
    Name TEXT,
    City TEXT
)
""")

# Creating the structure of table2: Products
cursor.execute("""
CREATE TABLE IF NOT EXISTS Products(
    ProductID INTEGER PRIMARY KEY,
    ProductName TEXT,
    Price REAL
)
""")

# Creating the structure of table3: Orders
cursor.execute("""
CREATE TABLE IF NOT EXISTS Orders(
    OrderID INTEGER PRIMARY KEY,
    CustomerID INTEGER,
    ProductID INTEGER,
    Quantity INTEGER,
    OrderDate TEXT,
    
    FOREIGN KEY (CustomerID) 
        REFERENCES Customers(CustomerID),
    FOREIGN KEY (ProductID)
        REFERENCES Products(ProductID)
)
""")
# Save the changes
conn.commit()

# Close the connection
conn.close()

print("Database and tables created successfully!")