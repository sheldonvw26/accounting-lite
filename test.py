
from invoice_model import InvoiceItem 
from invoice_items_db import add_invoice_item
from invoice_db import get_invoice_id
from products_db import get_product_id

invoice = get_invoice_id(1)
product = get_product_id(2)
total_units = 5

print(invoice.id)
print(product.id)


invoice_item = InvoiceItem(
    None,
    invoice,
    product,
    total_units
)
add_invoice_item(invoice, invoice_item)

print(invoice_item.id)