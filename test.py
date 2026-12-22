#how to add onject items to the invoice class 
from invoice_model import InvoiceItem , Invoice
from invoice_items_db import add_invoice_item , get_invoice_items
from invoice_db import get_invoice_id , get_invoices_db , add_invoice_db,  update_invoice
from products_db import get_product_id , update_product_db
from customers_db import get_customer_by_id, add_customer_db

invoice = get_invoice_id(3)
product = get_product_id(1)

invoice_items = get_invoice_items(invoice)

for item in invoice_items:
    print(item.id)
    print(item.invoice.id)
print("-------------")
for item in invoice_items:
    print(invoice.add_item(item))

invoice.display_invoice()