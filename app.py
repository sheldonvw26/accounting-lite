from flask import Flask, render_template, request, redirect, url_for
from customer_model import Customer
from customers_db import add_customer_db, get_customers_db, update_customer, get_customer_by_id, delete_customer
from product_model import Product
from products_db import get_products_db, add_product_db, get_product_id, update_product_db, delete_product
from invoice_model import Invoice , InvoiceItem
from invoice_db import get_invoices_db, add_invoice_db, get_next_invoice_number, get_invoice_id
from invoice_items_db import get_invoice_items, add_invoice_item
 
app = Flask(__name__)

#---------------------------------------------------------------------------------HOME PAGE-------------------------------------------------------------------------------
@app.route("/")
def home():

    return render_template("index.html")

#---------------------------------------------------------------------------------ALL CUSTOMER ROUTES---------------------------------------------------------------------
@app.route("/customers")    
def customers():

    customers = get_customers_db()

    return render_template("customers.html", customers=customers, status=request.args.get("status"))


@app.route("/customers/add",methods=["GET", "POST"])
def add_customer():

    if request.method == "POST":
        name = request.form.get("name")
        vat_number = request.form.get("vat_number")
        email = request.form.get("email")
        phone = request.form.get("phone")

        customer = Customer(
            name=name,
            vat_number=vat_number,
            email=email,
            phone=phone
        )       

        add_customer_db(customer)

        return redirect(url_for("customers"))
    
    return render_template("add_customer.html")


@app.route("/customers/edit/<int:customer_id>",methods=["GET", "POST"])
def edit_customer(customer_id):

    customer = get_customer_by_id(customer_id)

    if customer is None:
        return "customer not found", 404

    if request.method == "POST":
        name = request.form.get("name")
        vat_number = request.form.get("vat_number")
        email = request.form.get("email")
        phone = request.form.get("phone") 

        customer.name = name
        customer.vat_number = vat_number
        customer.email = email
        customer.phone = phone   

        update_customer(customer)

        return redirect(url_for("customers"))    

    return render_template("edit_customer.html", customer=customer)

    
@app.route("/customers/delete/<int:customer_id>", methods=["POST"])
def remove_customer(customer_id):

    deleted = delete_customer(customer_id)

    if deleted:
        return redirect(url_for("customers", status="deleted"))
    
    return redirect(url_for("customers", status="blocked"))



#---------------------------------------------------------------------ALL PRODUCT ROUTES---------------------------------------------------------------------------------
@app.route("/products")
def products():
    products = get_products_db()
    return render_template("products.html", products=products, status=request.args.get("status"))


@app.route("/products/add", methods=["GET", "POST"])
def add_product():

    if request.method == "POST":

        description = request.form.get("description")
        price = request.form.get("price")

        product = Product(
            description = description,
            price = price
        )
        add_product_db(product)

        return redirect(url_for("products"))
    
    return render_template("add_product.html")


@app.route("/products/edit/<int:product_id>", methods=["POST", "GET"])
def edit_product(product_id):
    product = get_product_id(product_id)

    if product is None:
        return "Product not found", 404

    if request.method == "POST":

        product.description = request.form.get("description")
        product.price = request.form.get("price")

        update_product_db(product)

        return redirect(url_for("products"))

    return render_template("edit_product.html", product=product)


@app.route("/products/delete/<int:product_id>", methods=["POST"])
def remove_product(product_id):

    deleted = delete_product(product_id)

    if deleted:
        return redirect(url_for("products", status="deleted"))
    
    return redirect(url_for("products", status="blocked"))

#------------------------------------------------------------------------------Invoice routes-------------------------------------------------------------------------------------

@app.route("/invoices")  
def invoices():

    invoices = get_invoices_db()
    return render_template("invoices.html", invoices=invoices )


@app.route("/invoices/add", methods=["GET", "POST"])
def add_invoice():
    
    customers = get_customers_db()
    
    if request.method == "POST":

        customer_id = int(request.form.get("customer_id"))
        invoice_date = request.form.get("invoice_date")

        customer = get_customer_by_id(customer_id)

        if customer is None:
            return f"Customer not found", 404
        
        new_invoice_num = get_next_invoice_number()

        invoice = Invoice(
            invoice_number = new_invoice_num,
            customer = customer,
            invoice_date = invoice_date,
            status = "draft"
        )
        add_invoice_db(invoice)
        return redirect(url_for("invoice_detail", invoice_id=invoice.id))

    return render_template("add_invoice.html", customers=customers)


@app.route("/invoices/<int:invoice_id>", methods=["GET","POST"])
def invoice_detail(invoice_id):

    invoice = get_invoice_id(invoice_id)
    
    if invoice is None:
        return f"Invoice not found", 404
    
    invoice.items = get_invoice_items(invoice)
    products = get_products_db()

    if request.method == "POST":
        product_id = int(request.form.get("product_id"))
        quantity =  int(request.form.get("quantity"))

        product = get_product_id(product_id)
        if product is None:
            return "Product does not exist"

        invoice_item = InvoiceItem(
            invoice= invoice,
            product= product,
            quantity= quantity,
            price= product.price

        )
        result = add_invoice_item(invoice, invoice_item)             #result recieves the returned value of add_invoice_item

        if result == "Items Added":
            return redirect(url_for("invoice_detail", invoice_id=invoice.id))

    return render_template("invoice_details.html", invoice=invoice , products=products)
    

if __name__ == "__main__":
    app.run() 
    
