import os
import json
from datetime import datetime
from flask import Flask, render_template, request, redirect, session

from products import PRODUCTS, get_product_by_id

app = Flask(__name__)
app.secret_key = "techshop-secret-key-2025"

ORDERS_DIR = "orders"
os.makedirs(ORDERS_DIR, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html", products=PRODUCTS)


@app.route("/cart")
def cart():
    cart_data = session.get("cart", {})
    cart_items = []
    total = 0.0

    for product_id_str, qty in cart_data.items():
        product = get_product_by_id(int(product_id_str))
        if product:
            subtotal = product["price"] * qty
            total += subtotal
            cart_items.append({**product, "qty": qty})

    return render_template("cart.html", cart_items=cart_items, total=total)


@app.route("/cart/add-item")
def cart_add_item():
    product_id = request.args.get("id", type=int)
    if product_id and get_product_by_id(product_id):
        cart = session.get("cart", {})
        key = str(product_id)
        cart[key] = cart.get(key, 0) + 1
        session["cart"] = cart
    return redirect("/")


@app.route("/cart/remove-item")
def cart_remove_item():
    product_id = request.args.get("id", type=int)
    if product_id:
        cart = session.get("cart", {})
        key = str(product_id)
        if key in cart:
            del cart[key]
            session["cart"] = cart
    return redirect("/cart")


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    cart_data = session.get("cart", {})
    cart_items = []
    total = 0.0

    for product_id_str, qty in cart_data.items():
        product = get_product_by_id(int(product_id_str))
        if product:
            total += product["price"] * qty
            cart_items.append({**product, "qty": qty})

    if request.method == "POST":
        order = {
            "full_name":      request.form.get("full_name"),
            "email":          request.form.get("email"),
            "phone":          request.form.get("phone"),
            "address":        request.form.get("address"),
            "payment_method": request.form.get("payment_method"),
            "items":          cart_items,
            "total":          total,
            "date":           datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

        print("\n--- New Order ---")
        print(f"  Name:    {order['full_name']}")
        print(f"  Email:   {order['email']}")
        print(f"  Phone: {order['phone']}")
        print(f"  Address:  {order['address']}")
        print(f"  Payment:   {order['payment_method']}")
        print(f"  Total:   {order['total']:.2f} RON")
        print(f"  Products:")
        for item in order["items"]:
            print(f"    - {item['name']} x{item['qty']}")
        print("------------\n")

        filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"
        filepath = os.path.join(ORDERS_DIR, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(order, f, ensure_ascii=False, indent=2)

        session["cart"] = {}

        return redirect("/")

    return render_template("checkout.html", cart_items=cart_items, total=total)


@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5000)
