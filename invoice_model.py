
class InvoiceItem:
    def __init__(self, id=None, invoice=None, product=None, quantity=0, price=0):
        self.id = id
        self.invoice = invoice
        self.product = product
        self.quantity = quantity
        self.price = price
       

    def get_total(self):
        total = round(self.quantity * self.price, 2)
        return total


class Invoice:
    def __init__(self, id= None, invoice_number= "", customer=None, invoice_date="", status=""):
        self.id = id
        self.invoice_number = invoice_number
        self.customer = customer
        self.invoice_date = invoice_date
        self.status = status
        self.items =[]
#can improve so 2 new items cant be added with id = None
    def add_item(self, item):
        for invoice_item in self.items:
            if item.id == invoice_item.id:
                return "item already exisit"

        else:
            self.items.append(item)
            return "item added"

    def display_invoice(self):
        print(f"Invoice number: {self.invoice_number}")
        print(f"Customer: {self.customer.name}")
        print()
        self.display_items()                                                      #shows all items, quantity and the total 
        print()
        print(f"Invoice subtotal: R{self.subtotal():.2f}")
        print(f"VAT: R{self.vat():.2f}")
        print(f"Grand total: R{self.get_grand_total()}")


    def get_grand_total(self):
        grand_total = round(self.vat() + self.subtotal(), 2)
        return grand_total

    def subtotal(self):                             #returns the total of all the items in the invoice
        total = 0
        for item in self.items:
            total += item.get_total()
        return total

    def vat(self):
        vat_total = round(self.subtotal() * 0.15, 2)
        return vat_total
           

    def display_items(self):                            #funtion is here and not in invoice items becuase this class knows all the items and invoice item only know about 1 item

        for item in self.items:
            print(
                
                f"{item.product.description}: "
                f" X{item.quantity} "
                f" R{item.get_total():.2f}"
            )
    def update_invoice_number(self, new_invoice_number):
        self.invoice_number = new_invoice_number

    def update_invoice_date(self, new_invoice_date):
        self.invoice_date = new_invoice_date

    def uodate_invoice_status(self, new_invoice_status):
        self.status = new_invoice_status



