import json
from customer import Product

loaded_products = []

with open("products.json", "r") as file:
    product_data = json.load(file)

#creates the product object from the product_data list
for product in product_data:  
    loaded_product = Product.from_dict(product)   
    loaded_products.append(loaded_product)                          #

for product in loaded_products:
#
    print(product.description)                                    #how to access an attribute of an object in a class 