
from invoice_model import Invoice
from invoice_db import add_invoice_db, get_invoices_db, get_invoice_id, update_invoice, cancel_invoice
from customers_db import get_customer_by_id

invoice = get_invoice_id(2)

print(cancel_invoice(invoice.id))
#invoice.invoice_number = "INV001"
#invoice.status = "draft"


#print(update_invoice(invoice))


invoices = get_invoices_db()

for invoice in invoices:
    print(invoice.id)
    print(invoice.invoice_number)                            
    print(invoice.customer.id)
    print(invoice.invoice_date)
    print(invoice.status)
    print("_____________")

