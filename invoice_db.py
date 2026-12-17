import sqlite3
from invoice_model import Invoice
from customers_db import get_customer_by_id

def add_invoice_db(invoice):
    connection = sqlite3.connect("accounting.db")

    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO invoices( invoice_number, customer_id, invoice_date, status) VALUES(?, ?, ?, ?)",
        (
           invoice.invoice_number,
           invoice.customer.id,
           invoice.invoice_date,
           invoice.status 
        )
    )
    connection.commit()
    invoice.id = cursor.lastrowid             #assigns the id to the invoice object
    connection.close()

def get_invoices_db():
    connection = sqlite3.connect("accounting.db")

    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM invoices"
    )

    invoices_data = cursor.fetchall()
    
    invoices = []

    for invoice_data in invoices_data:
        customer = get_customer_by_id(invoice_data[2])             #customer = customer.id   
        invoice = Invoice(
            invoice_data[0],
            invoice_data[1],
            customer,
            invoice_data[3],
            invoice_data[4]
        )

        invoices.append(invoice)
        
    connection.close()
    return invoices