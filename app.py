from flask import Flask, render_template, request, redirect, url_for
from customer_model import Customer
from customers_db import add_customer_db, get_customers_db
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/customers")    
def customers():
    customers = get_customers_db()
    return render_template("customers.html", customers=customers)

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

if __name__ == "__main__":
    app.run()
    
   