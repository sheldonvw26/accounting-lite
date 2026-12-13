from customer import Customer

customer_dict = {
    "name": "Dischem",
    "vat_number": "123456789",
    "email": "accounts@dischem.co.za",
    "phone": "0111234567"
}

customer1 = Customer(                         #creats a new object from customer_dict
    customer_dict["name"],
    customer_dict["vat_number"],
    customer_dict["email"],
    customer_dict["phone"]
)

print(customer1.name)
print(customer1.email)
