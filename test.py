#how to add onject items to the invoice class 
from invoice_model import InvoiceItem , Invoice
from invoice_items_db import add_invoice_item , get_invoice_items
from invoice_db import get_invoice_id , get_invoices_db , add_invoice_db,  update_invoice
from products_db import get_product_id , update_product_db
from customers_db import get_customer_by_id, add_customer_db, get_customers_db

customers = get_customers_db()

for customer in customers:
    print(customer.id)
    print(customer.name)