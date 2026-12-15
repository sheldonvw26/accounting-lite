from product_model import Product
import json

#converts the object into dict and saves it to json
def save_product(products):                           #products-wil be a list of products( products = [shirt, beanie])
    products_data = []

    for product in products:
        products_data.append(product.to_dict())           #converts object (shirt or beanie) to a dict like in the json file


    with open("products.json", "w") as file:
        json.dump(products_data, file, indent=4)


#converts json into a list of dict 
def load_product():
    products_data = []
    loaded_products = []
    with open("products.json", "r") as file:
        products_data = json.load(file)

    for product in products_data:  
        loaded_product = Product.from_dict(product) 
        loaded_products.append(loaded_product)
    return loaded_products                         

