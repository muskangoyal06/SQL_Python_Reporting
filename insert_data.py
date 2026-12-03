import sqlite3

# Connect to the database
conn = sqlite3.connect("C:/Users/Muskan Goyal/OneDrive/Python Projects/SQL + Python Reporting Project/database/sales.db")

# Create a cursor for executing SQL commands
cursor = conn.cursor()

# Enable foreign key support
cursor.execute("PRAGMA foreign_keys = ON;")

'''
# Insert Charlie
cursor.execute("""
    INSERT INTO Customers (CustomerID, Name, City)
    VALUES (3, 'Charlie', 'Bengaluru')
""")

# Insert Laptop
cursor.execute("""
    INSERT INTO Products (ProductID, ProductName, Price)
    VALUES (1, 'Laptop', 55000)
""")

# Insert Mouse
cursor.execute("""
    INSERT INTO Products (ProductID, ProductName, Price)
    VALUES (2, 'Mouse', 800)
""")

# Insert Keyboard
cursor.execute("""
    INSERT INTO Products (ProductID, ProductName, Price)
    VALUES (3, 'Keyboard', 1500)
""")
'''

cursor.execute("""
    INSERT INTO Orders (OrderID, CustomerID, ProductID, Quantity, OrderDate)
    VALUES (3, 3, 3, 1, '2026-01-07')
""")

# Save the changes
conn.commit()

# Close the connection
conn.close()

print("Data inserted successfully!")


