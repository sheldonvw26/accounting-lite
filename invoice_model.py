
class InvoiceItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
        

    def total(self):                                           #returns the total of 1 item in the invoice
        return self.quantity * self.product.price



class Invoice:
    def __init__(self, id= None, invoice_number= "", customer=None,invoice_date="", status=""):
        self.id = id
        self.invoice_number = invoice_number
        self.customer = customer
        self.invoice_date = invoice_date
        self.status = status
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
        vat_total = round(self.subtotal() * 0.15, 2)
        return vat_total
        

        

    def display_items(self):                            #funtion is here and not in invoice items becuase this class knows all the items and invoice item only know about 1 item

        for item in self.items:
            print(
                
                f"{item.product.description}: "
                f" X{item.quantity} "
                f" R{item.total():.2f}"
            )
