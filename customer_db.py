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

#gets a customer by id in the customers table
def get_customer_by_id(id):

    connection = sqlite3.connect("accounting.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM customers WHERE id = ?", (id,)            #id,- have to add a , if its a single item in a tuple
    )
    #store the single tuple as an object
    customer_data = cursor.fetchone()                             #returns none if the id does not exists

    if customer_data is not None:
        customer = Customer(                            #if its one item you can add it directly no need for a loop
            customer_data[0],
            customer_data[1],
            customer_data[2],
            customer_data[3],
            customer_data[4]
        )

        connection.close()
        return customer

    else:
        customer = None
        connection.close()
        return customer
