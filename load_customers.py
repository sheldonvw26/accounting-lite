import json
from customer_model import Customer

loaded_customers = []

with open("customers.json", "r") as file:
    customers_data = json.load(file)

#creates the customer object from the customer_data list
for customer in customers_data:  
    loaded_customer = Customer.from_dict(customer)   
    loaded_customers.append(loaded_customer)                          #




#    loaded_customer = Customer(                               #loaded_customer becomes an object and cant be looped through
#        customer["name"],                                     #use customer as the first dictionary and not customers_data as all the dictionaries
#        customer["vat_number"],
#        customer["email"],
#        customer["phone"]
#    )
#    loaded_customers.append(loaded_customer)

for customer in loaded_customers:
#    print(type(customer))                                   #how to get the type of something
    print(customer.name)                                    #how to access an attribute of an object in a class 
