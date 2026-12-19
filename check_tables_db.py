import sqlite3

connection = sqlite3.connect("accounting.db")

connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

#Asks SQLite to show us the columns in the invoice_items table
cursor.execute("PRAGMA table_info(invoice_items)")

columns = cursor.fetchall()

for column in columns:
    print(column)

connection.close()