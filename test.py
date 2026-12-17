
from invoice_model import Invoice
from invoice_db import add_invoice_db, get_invoices_db
from customers_db import get_customer_by_id

customer = get_customer_by_id(1)

print(customer.id)
print(customer.name)


invoice = Invoice(
    None,
    "TEST-INV001",
    customer,
    "30/12/2026",
    "paid"
)
add_invoice_db(invoice)


invoices = get_invoices_db()

for invoice in invoices:
    print(invoice.id)
    print(invoice.customer.name)
    print(invoice.invoice_number)
    print(invoice.invoice_date)
    print(invoice.status)













#   ---------------------how to access the products table in db --------------------

#from products_db import add_product_db, get_products_db, update_product_db, get_product_id, delete_product
#from product_model import Product


#products = get_products_db()
#product = get_product_id(3)

#for the None error --------------
#if product is not None:
#    delete_product(product.id)

#else:
#    print("Product not found not found")
#products = get_products_db()

#for product in products:
#    print(product.id)
#    print(product.description)




#products = get_products_db()     

#for product in products:              #how to get all details about products in the prodcuts table
#    print(product.id)
#    print(product.description)
#    print(product.price)





#how to create object and store in product tables db

#new_product = Product(
#    None,
#    "Shirt",
#    150.50
#    )
#add_product_db(new_product)




#            ---------------how to access the customers table in the db--------------------------

#from customer_db import get_customers_db, get_customer_by_id, update_customer, delete_customer
#from customer_model import Customer

#new_customer = Customer( None, "Makro", "987654321", "accounts@makro.co.za", "0117654321" )
#customers = get_customers_db()
#customer = get_customer_by_id(3)

#delete_customer(customer.id)                                      #delete customer needs the id to delete 
#customers = get_customers_db()

#for customer in customers:
#    print(customer.id)
#    print(customer.name)







#print(customers)
#print()
#for customer in customers:
#    print(customer.id)
#    print(customer.name)
#print()

#customer = get_customer_by_id(1)
#print(customer.name)
#print(customer.id)







#customer.update_email("newemail@dischem.co.za")                    #updates the customer object in python memory
#update_customer(customer)                                          #updates the new object to the database
#customer = get_customer_by_id(1)                                   #get the customer from the database again to see if the customer did update in the db
#print(customer.id)
#print(customer.email)

















#loads the data into the json file
#import json


#products = [
#    {
#    "description": "Shirt",
#    "price": 150.50
#    },
#    {
#    "description": "Beanie",
#    "price": 25.50
#    }
#]

#customers = [                                                             #this is a list with dictionaries inside
#    {
#        "name": "Dischem",
#        "vat_number": "123456789",
#        "email": "accounts@dischem.co.za",
#        "phone": "0111234567"
#    },
#    {
#        "name": "Makro",
#        "vat_number": "987654321",
#        "email": "accounts@makro.co.za",
#        "phone": "0119876543"
#    }
#]
    
#with open("products.json", "w") as file:
#    json.dump(products, file, indent=4)

#with open("customers.json", "w") as file:
#    json.dump(customers, file, indent=4)


#with open("customers.json", "r") as file:
#    customer_data = json.load(file)                    #json.load() converts the data to python dictionary and stores it in customer_data





#print(customer_data)
#print()
#print(customer_data[0]["name"])                          # how to get data out of the list with dictionaries
#print()
#print(customer_data[1]["name"])
#print()
#for customer in customer_data:
#    print(customer["name"])





#from customer import customers 


#name = "Dischem"

#file = open("customers.txt", "w")                                #opens customers.txt for writing

#file.write(name)                                                 #writes the veriable name inside the txt file

#file.close()                                                     #closes the file

#with open("customers.txt", "w") as file:                          #writes the txt file
#    for customer in customers:
#       file.write(customer.name + "\n")                          #\n sotres overy name on a new line

#with open("customers.txt", "w") as file:                          #stores all customer details with a funtion
#    for customer in customers:
#        file.write(customer.customer_details() + "\n")                          


#with open("customers.txt", "r") as file:                           # The file automatically closes
    #content = file.read()                                          #stores the data in the variable

#print(content)





#print(product1.to_dict())
#print(product2.to_dict())
#invoice1.display_invoice()
#print("_________________________")
#print(product1.description)
#print(product1.price)
#print(invoice_item1.product.description)
#print(invoice_item1.total())

#invoice1.add_item(invoice_item1)                                           #adds the items(1 and 2) of the invoice to the object items
#invoice1.add_item(invoice_item2)                                            

#for customer in customers:                                                 #shows all customers names
#    customer.display_name()
#    print("____________________")


#print(customer1.email)
#customer1.update_email("newaccounts@dischem.co.za")                         #updates the email of customer1
#print()
#print(customer1.email)
#print(invoice1.customer.name)   
#print(invoice1.invoice_number)
#print(invoice1.customer.email)
#print(invoice1.customer.phone)
#print()
#print(invoice_item1.total())                                                 # calculates the the total ove one item in an invoice
#invoice1.display_invoice()

#print()
#for item in invoice1.items:                                                   #shows all the items in invoice1
    #print(item.description)
#print()
#print(f"Invoice Total: R{invoice1.calculate_total():.2f}")                   #shows the total off all items in an invoice
#customer1.display_name()
#invoice1.display_invoice()
#print("__________________________")
#invoice2.display_invoice()
#customer2.display_name()
#print(customer1.to_dict())
#print(customer2.to_dict())
#invoice1.add_item(invoice_item1)                                           #adds the items(1 and 2) of the invoice to the object items
#invoice1.add_item(invoice_item2)  

#print(product1.to_dict())
#print(product2.to_dict())
#invoice1.display_invoice()
#print("_________________________")
#print(product1.description)
#print(product1.price)
#print(invoice_item1.product.description)
#print(invoice_item1.total())

#invoice1.add_item(invoice_item1)                                           #adds the items(1 and 2) of the invoice to the object items
#invoice1.add_item(invoice_item2)                                            

#for customer in customers:                                                 #shows all customers names
#    customer.display_name()
#    print("____________________")


#print(customer1.email)
#customer1.update_email("newaccounts@dischem.co.za")                         #updates the email of customer1
#print()
#print(customer1.email)
#print(invoice1.customer.name)   
#print(invoice1.invoice_number)
#print(invoice1.customer.email)
#print(invoice1.customer.phone)
#print()
#print(invoice_item1.total())                                                 # calculates the the total ove one item in an invoice
#invoice1.display_invoice()

#print()
#for item in invoice1.items:                                                   #shows all the items in invoice1
    #print(item.description)
#print()
#print(f"Invoice Total: R{invoice1.calculate_total():.2f}")                   #shows the total off all items in an invoice
#customer1.display_name()
#invoice1.display_invoice()
#print("__________________________")
#invoice2.display_invoice()
#customer2.display_name()
#print(customer1.to_dict())
#print(customer2.to_dict())
