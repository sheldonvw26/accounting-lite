import sqlite3

connection = sqlite3.connect("accounting.db")                     #connects to the db file


cursor = connection.cursor()                                   #writes in the db

#creates customer tabels
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
vat_number TEXT, 
email TEXT,
phone TEXT)
""")

#saves changes
connection.commit()

print("Customers table created successfully")

#closes db connection
connection.close()


