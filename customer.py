class Customer:
    def __init__(self, name, vat_number, email, phone):
        self.name = name
        self.vat_number = vat_number
        self.email = email
        self.phone = phone

    def customer_details(self):                                                                #returns the details of the customers as a string
        return (
            f"{self.name},"                                                                    #notice no spaces for better sorting later
            f"{self.vat_number},"
            f"{self.email},"
            f"{self.phone}"
        )

    def display_name(self):
        print(self.name)

    def update_email(self,new_email):
        self.email = new_email

    def to_dict(self):                                                                            #customer.to_dict() converts customers objects to dict format
        return{                                                                                   #{} creates a dictionary
            "name": self.name,
            "vat_number": self.vat_number,
            "email": self.email,
            "phone": self.phone   
        } 
    
    @classmethod
    def from_dict(cls, data):                                                    #oppostite of to_dict()
                                                                                 #converts dict to customers objects
        return cls(
            data["name"],
            data["vat_number"],
            data["email"],
            data["phone"]
        )

        


class InvoiceItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
        

    def total(self):                                           #returns the total of 1 item in the invoice
        return self.quantity * self.product.price



class Invoice:
    def __init__(self, invoice_number, customer):
        self.invoice_number = invoice_number
        self.customer = customer
        self.items =[]

    def add_item(self, item):
        self.items.append(item)

    def display_invoice(self):
        print(f"Invoice number: {self.invoice_number}")
        print(f"Customer: {self.customer.name}")
        print()
        self.display_items()                                                      #shows all items, quantity and the total 
        print()
        print(f"Invoice subtotal: R{self.subtotal():.2f}")
        print(f"VAT: R{self.vat():.2f}")
        print(f"Grand total: R{self.vat() + self.subtotal():.2f}")


    def subtotal(self):                             #returns the total of all the items in the invoice
        total = 0
        for item in self.items:
            total += item.total()
        return total

    def vat(self):
        vat_total = round(self.calculate_total() * 0.15, 2)
        return vat_total
        

        

    def display_items(self):                            #funtion is here and not in invoice items becuase this class knows all the items and invoice item only know about 1 item

        for item in self.items:
            print(
                
                f"{item.product.description}: "
                f" X{item.quantity} "
                f" R{item.total():.2f}"
            )
class Product:
    def __init__(self, description, price):
        self.description = description
        self.price = price

    def to_dict(self):
        return {
            "description": self.description,
            "price": self.price
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            data["description"],
            data["price"]
        )
        
customer1 = Customer(
    "Dischem",
    "123456789",
    "acounts@dischem.co.za",
    "0111234567"
)

customer2 = Customer(
    "Makro",
    "987654321",
    "accounts@makro.co.za",
    "0119876543"
)

invoice1 = Invoice(
    "INV001",
    customer1
)

invoice2 = Invoice(
    "INV002",
    customer2
)


customers = [
    customer1,
    customer2
]

product1 = Product(
    "Shirt",
    150.50
)
product2 = Product(
    "Beanie",
    25.50
)

products = [
    product1,
    product2
]


invoice_item1 = InvoiceItem(
    product1,
    10 
)


invoice_item2 = InvoiceItem(
    product2,
    5,  
)

invoice1.add_item(invoice_item1)                                           #adds the items(1 and 2) of the invoice to the object items
invoice1.add_item(invoice_item2)  

print(product1.to_dict())
print(product2.to_dict())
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
