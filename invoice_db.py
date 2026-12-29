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
            customer,                                              #customer is the object
            invoice_data[3],
            invoice_data[4]
        )

        invoices.append(invoice)
        
    connection.close()
    return invoices


def get_invoice_id(id):
    connection = sqlite3.connect("accounting.db")

    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM invoices WHERE id = ?", (id,)
    )

    invoice_data = cursor.fetchone()

    if invoice_data is not None:
        customer = get_customer_by_id(invoice_data[2])                           #has to be insite if statement because None cant be indexed
        invoice = Invoice(
            invoice_data[0],
            invoice_data[1],
            customer,
            invoice_data[3],
            invoice_data[4]
        )

        connection.close()
        return invoice
    
    else:
        invoice = None

        connection.close()
        return invoice

def update_invoice(invoice):
    connection = sqlite3.connect("accounting.db")

    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT status FROM invoices WHERE id = ?", (invoice.id,)
    )

    invoice_data = cursor.fetchone()


    if invoice_data is None:
        connection.close()
        return "Invoice not found"
    
    else:
        invoice_status = invoice_data[0]


    
    if invoice_status == "draft":
        cursor.execute(
            "UPDATE invoices SET invoice_number = ?, invoice_date = ?, status = ? WHERE id = ?",
            (
                invoice.invoice_number,
                invoice.invoice_date,
                invoice.status,
                invoice.id
            )
        )

        connection.commit()
        connection.close()
        return "Invoice updated"

    else:
        
        connection.close()
        return "Invoice can not be edited"


def cancel_invoice(invoice_id):
    connection = sqlite3.connect("accounting.db")

    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT status FROM invoices WHERE id = ?",(invoice_id,)
    )
    invoice_data = cursor.fetchone()

    if invoice_data is None:
        connection.close()
        return "Invoice does not exist"

    else:
        invoice_status = invoice_data[0]


    if invoice_status == "draft":
        cursor.execute(
            "UPDATE invoices SET status = ? WHERE id = ?", ("cancelled", invoice_id)
        )
        
        connection.commit()
        connection.close()

        return "Invoice cancelled"

    else:
        connection.close()

        return "Cancellation rejected"

#genarates the next available invoice number and cant be duolicates
def get_next_invoice_number():

    connection = sqlite3.connect("accounting.db")

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT invoice_number FROM invoices"
        )

        invoices_data = cursor.fetchall()

        invoice_ids = []

        for invoice_data in invoices_data:
            invoice_number = invoice_data[0]

            number = int(invoice_number[3:])

            invoice_ids.append(number)

        next_number = max(invoice_ids, default=0) + 1

        return f"INV{next_number:03d}"

    finally:
        connection.close()