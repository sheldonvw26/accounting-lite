#how to check items in invoice_items table
from invoice_model import InvoiceItem 
from invoice_items_db import add_invoice_item , get_invoice_items
from invoice_db import get_invoice_id
from products_db import get_product_id

invoice = get_invoice_id(1)
product = get_product_id(1)

invoice_items = get_invoice_items(invoice)

for item in invoice_items:
    print(f'id: {item.id}')
    print(f'invoice id: {item.invoice.id}')
    print(f'product id: {item.product.id}')
    print(f'product quantity: {item.quantity}')
    print(f'price: R{item.product.price}')
    print("_______")
