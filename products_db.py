#contols the products table in the db 
import sqlite3
from  product_model import Product 


def add_product_db(product):                                 #accepts a product object(orange)
    connection = sqlite3.connect("accounting.db")

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO products(description, price) VALUES (?, ?)",(product.description, product.price)
    )

    connection.commit()
    product.id = cursor.lastrowid                              #This assigns the generated database ID to the Python Product object
    print("Product added")
    connection.close()


def get_products_db():
    connection = sqlite3.connect("accounting.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM products"
    )

    products_data = cursor.fetchall()
    products = []

    for product_data in products_data:
        product = Product(
            product_data[0],
            product_data[1],
            product_data[2]
        )
        products.append(product)

    connection.close()
    return products


def get_product_id(id):
    connection = sqlite3.connect("accounting.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM products WHERE id = ?",(id,)
    )
    product_data = cursor.fetchone()                   #if id does not exist reurns none 

    if product_data is not None:

        product = Product(
            product_data[0],
            product_data[1],
            product_data[2]
        )
        connection.close()
        return product
    else:
        product = None
        connection.close()
        return product


def update_product_db(product):

    connection = sqlite3.connect("accounting.db")
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE products SET description = ?, price = ? WHERE id = ?",
        (
            product.description,
            product.price,
            product.id
        )
            
    )

    connection.commit()
    connection.close()


def delete_product(product_id):

    connection = sqlite3.connect("accounting.db")
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM products WHERE id = ?", (product_id,)
        )
        
        connection.commit()
        return cursor.rowcount == 1
    
    except sqlite3.IntegrityError:                              
        connection.rollback()                                   
        return False

    finally:
        connection.close()
