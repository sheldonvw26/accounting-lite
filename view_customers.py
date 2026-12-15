import sqlite3

connection = sqlite3.connect("accounting.db")

cursor = connection.cursor()

#gets all (*) the customers data from the customer table
cursor.execute(
    "SELECT * FROM customers"
)

#gets all rows from the query and returns them as a list/tuple
customers = cursor.fetchall()  

for customer in customers:
    print(customer)
