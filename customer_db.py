import sqlite3
from customer_model import Customer

#adds a customer onject to the customer table in the db
def add_customer_db(customer):

    connection = sqlite3.connect("accounting.db")

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO customers(name, vat_number, email, phone) VALUES (?, ?, ?, ?)",
        (
            customer.name,
            customer.vat_number,
            customer.email,
            customer.phone
        )
    )

    connection.commit()

    connection.close()


def get_customers_db():

    connection = sqlite3.connect("accounting.db")

    cursor = connection.cursor()

    #gets all (*) the customers data from the customer table
    cursor.execute(
        "SELECT * FROM customers"
    )

    #gets all rows from the query and returns them as a list of tuples
    customers_data  = cursor.fetchall()

    #stores the list of tuples as a list of objects 
    customers = []

    for customer_data in customers_data:
        customer = Customer(
            customer_data[0],
            customer_data[1],
            customer_data[2],
            customer_data[3],
            customer_data[4]
        )
        customers.append(customer)

    connection.close()
    return customers
               
