#loads the data into the json file
import json


products = [
    {
    "description": "Shirt",
    "price": 150.50
    },
    {
    "description": "Beanie",
    "price": 25.50
    }
]

customers = [                                                             #this is a list with dictionaries inside
    {
        "name": "Dischem",
        "vat_number": "123456789",
        "email": "accounts@dischem.co.za",
        "phone": "0111234567"
    },
    {
        "name": "Makro",
        "vat_number": "987654321",
        "email": "accounts@makro.co.za",
        "phone": "0119876543"
    }
]
    
with open("products.json", "w") as file:
    json.dump(products, file, indent=4)

with open("customers.json", "w") as file:
    json.dump(customers, file, indent=4)


with open("customers.json", "r") as file:
    customer_data = json.load(file)                    #json.load() converts the data to python dictionary and stores it in customer_data

#print(customer_data)
#print()
#print(customer_data[0]["name"])                          # how to get data out of the list with dictionaries
#print()
#print(customer_data[1]["name"])
#print()
#for customer in customer_data:
#    print(customer["name"])