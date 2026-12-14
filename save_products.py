#loads the json file data into the objects
import json
from customer import Product

products_data = []

with open("products.json", "r") as file:
    products_data = json.load(file)

#creates the product object from the products_data list
for product in products_data:                               
    loaded_product = Product.from_dict(product)            
    products_data.append(loaded_product)


for product in products_data:
    print(product.description)                  