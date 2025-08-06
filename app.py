from flask import Flask, render_template, session, redirect, url_for, request, flash

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Required for using sessions

# Sample products
products = {
    1: {"name": "Laptop", "price": 1000},
    2: {"name": "Mouse", "price": 25},
    3: {"name": "Keyboard", "price": 45},
    4: {"name": "Monitor", "price": 250},
}

# Dummy user
USER_CREDENTIALS = {"admin": "123"}

@app.route("/")
def home():
    return render_template("home.html", products=products)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
            session["user"] = username
            flash("Login successful!", "success")
            return redirect(url_for("home"))
        else:
            flash("Invalid username or password!", "danger")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    session.pop("cart", None)
    flash("You have been logged out.", "info")
    return redirect(url_for("home"))

@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    if "cart" not in session:
        session["cart"] = {}

    cart = session["cart"]
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    session["cart"] = cart
    flash(f"Added {products[product_id]['name']} to cart.", "success")
    return redirect(url_for("home"))

@app.route("/cart")
def cart():
    cart = session.get("cart", {})
    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        product = products[int(product_id)]
        subtotal = product["price"] * quantity
        total += subtotal
        cart_items.append({"id": product_id, "name": product["name"], "price": product["price"], "quantity": quantity, "subtotal": subtotal})

    return render_template("cart.html", cart_items=cart_items, total=total)

@app.route("/remove_from_cart/<int:product_id>")
def remove_from_cart(product_id):
    cart = session.get("cart", {})
    if str(product_id) in cart:
        cart.pop(str(product_id))
    session["cart"] = cart
    flash("Item removed from cart.", "info")
    return redirect(url_for("cart"))

@app.route("/checkout")
def checkout():
    if "user" not in session:
        flash("Please log in to checkout!", "warning")
        return redirect(url_for("login"))

    session.pop("cart", None)
    flash("Thank you for your purchase!", "success")
    return render_template("checkout.html")

@app.route("/payment", methods=["GET", "POST"])
def payment():
    if "user" not in session:
        flash("Please log in to proceed to payment!", "warning")
        return redirect(url_for("login"))

    if request.method == "POST":
        # Here, you'd normally process the payment with a payment gateway
        flash("Payment successful! Thank you for your purchase.", "success")
        session.pop("cart", None)
        return redirect(url_for("checkout"))

    return render_template("payment.html")

if __name__ == "__main__":
    app.run(debug=True)