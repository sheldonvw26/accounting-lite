import json
from product_model import Product

products_data = []

with open("products.json", "r") as file:
    product_data = json.load(file)

#creates the product object from the product_data list
for product in product_data:  
    loaded_product = Product.from_dict(product)                    #
    products_data.append(loaded_product)                          #

for product in products_data:
#
    print(product.description)                                    #how to access an attribute of an object in a class 