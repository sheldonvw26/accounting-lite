#how to check items in invoice_items table
from invoice_model import InvoiceItem, Invoice
from invoice_items_db import add_invoice_item , get_invoice_items
from invoice_db import get_invoice_id , get_invoices_db , add_invoice_db,  update_invoice
from products_db import get_product_id , update_product_db
from customers_db import get_customer_by_id, add_customer_db

invoice = get_invoice_id(3)
product = get_product_id(1)
total_units = 15


invoice_item = InvoiceItem(
    None,
    invoice,
    product,
    total_units,
    product.price
)
print(add_invoice_item(invoice, invoice_item))
invoice_items = get_invoice_items(invoice)
invoices = get_invoices_db()

for invoice in invoices:
    print(invoice.id)
    print(invoice.status)
    print("___________________________")

print("---------------------------------------------------------------")
for item in invoice_items:
    print(f'id: {item.id}')
    print(f'invoice id: {item.invoice.id}')
    print(f'product id: {item.product.id}')
    print(f'product quantity: {item.quantity}')
    print(f'price: R{item.price}')                                #price oraginaly stored
    print(f'current price: R{item.product.price}')                                      #the current price of the product
    print("_______")
