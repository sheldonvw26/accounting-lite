import sqlite3

connection = sqlite3.connect("accounting.db")

cursor = connection.cursor()

#creates the values of the customers table
cursor.execute(
    "INSERT INTO customers(name, vat_number, email, phone) VALUES (?, ?, ?, ?)",
    ("Dischem", "12345678", "accounts@dischem.co.za", "0111234567")
)

connection.commit()
print("customer added successfuly")
connection.close()