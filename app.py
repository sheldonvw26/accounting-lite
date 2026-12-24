from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/customers")
def customers():
    return render_template("customers.html")

@app.route("/customer/add")
def add_customer():
    return render_template("add_customer.html")

if __name__ == "__main__":
    app.run()
    
        