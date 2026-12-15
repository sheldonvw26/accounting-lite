from customer_model import Customer
import json

#converts the object into dict and saves it to json
def save_customer(customers):                           #customers-wil be a list of customers( customers = [customer1, customer2])
    customers_data = []

    for customer in customers:
        customers_data.append(customer.to_dict())           #converts object (customer1 or customer2) to a dict like in the json file


    with open("customers.json", "w") as file:
        json.dump(customers_data, file, indent=4)


#converts json into a list of dict 
def load_customer():
    customers_data = []

    with open("customers.json", "r") as file:
        customers_data = json.load(file)

    for customer in customers_data:  
        loaded_customer = Customer.from_dict(customer)                    
        customers_data.append(loaded_customer)                          

    for customer in customers_data:
    #
        print(customer.name)                            