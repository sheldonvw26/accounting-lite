import sqlite3

def add_invoice_item(invoice, invoice_item):
    connection = sqlite3.connect("accounting.db")

    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM invoices WHERE id = ?", (invoice.id,)
    )
    invoice_id = cursor.fetchone()

    cursor.execute(
        "SELECT * FROM products WHERE id = ?",(invoice_item.product.id,)
    )
    product_id = cursor.fetchone()

    if invoice_id and product_id is not None:
        cursor.execute(
            "INSERT INTO invoice_items(invoice_id, product_id, quantity, unit_price) VALUES (?, ?, ?, ?)",
            (
                invoice.id,
                invoice_item.product.id,
                invoice_item.quantity,
                invoice_item.price 
            ) 
        )

        invoice_item.id = cursor.lastrowid
        connection.commit()
        connection.close()
    else:
        connection.close()
        return "Invoice ID and Product ID is reqired"
