
from invoice_model import InvoiceItem 
from invoice_items_db import add_invoice_item , get_invoice_items
from invoice_db import get_invoice_id
from products_db import get_product_id

invoice = get_invoice_id(1)
product = get_product_id(1)

invoice_items = get_invoice_items(invoice)

for item in invoice_items:
    print(item.id)
    print(item.invoice.id)
    print(item.product.id)
    print(item.quantity)
    print("_______")
