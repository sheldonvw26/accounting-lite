import sqlite3

connection = sqlite3.connect("accounting.db")                     #connects to the db file

connection.execute("PRAGMA foreign_keys = ON")                #With foreign keys enabled, this prevents an invoice from referencing a nonexistent customer

cursor = connection.cursor()                                   #writes in the db

#creates customer tabele
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
vat_number TEXT, 
email TEXT,
phone TEXT)
""")


#creates products table
cursor.execute(
    """CREATE TABLE IF NOT EXISTS products(id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT,
    price REAL
    )
    """
)


#creates invoices table
cursor.execute(
    """CREATE TABLE IF NOT EXISTS invoices(id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_number TEXT,
    customer_id INTEGER,
    invoice_date TEXT,
    status TEXT,

    FOREIGN KEY (customer_id) REFERENCES customers(id)                
    )
    """
)
#FOREIGN KEY (customer id)-We're identifying the column in the invoices table that connects to another table
#REFERENCES customers(id)-The customer_id value in this invoice refers to the id column in the customers table


cursor.execute(
    """CREATE TABLE IF NOT EXISTS invoice_items(id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK(quantity > 0),
    unit_price_cents INTEGER NOT NULL CHECK(unit_price_cents >= 0),

    FOREIGN KEY (invoice_id) REFERENCES invoices(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
    )"""
)
connection.commit()


#closes db connection
connection.close()


