import sqlite3
from invoice_model import InvoiceItem
from invoice_db import get_invoice_id
from products_db import get_product_id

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

    
    if invoice_id is not None and invoice_id[4] == "draft":
        
        if product_id is not None:

            if invoice_item.price > 0 :

                if invoice_item.quantity > 0:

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
                    return "Items Added"
                
                else:
                    connection.close()
                    return "quantity must be more than 0 items"
                
            else:
                connection.close()
                return "price must be a positive value"
            
        else:
            connection.close()
            return "product does not exist"        
        
    elif invoice_id is None:
        connection.close()
        return "invoice does not exists" 
    
    else:
        connection.close()
        return "Invoice status is not 'draft'"

def get_invoice_items(invoice):
    connection = sqlite3.connect("accounting.db")

    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM invoice_items WHERE invoice_id = ?",(invoice.id,)
    )

    items_data = cursor.fetchall()
    items = []

    for item_data in items_data:
        invoice_id = get_invoice_id(item_data[1])
        product_id = get_product_id(item_data[2])

        item = InvoiceItem(
            item_data[0],
            invoice_id,
            product_id,
            item_data[3],
            item_data[4]  
        )
        items.append(item)

    connection.close()
    return items
