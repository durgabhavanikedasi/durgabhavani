import os
from flask import Flask, jsonify

app = Flask(__name__)

# Grocery products
products = [
    {"id": 1, "name": "Rice", "price": 60},
    {"id": 2, "name": "Milk", "price": 30},
    {"id": 3, "name": "Sugar", "price": 45},
    {"id": 4, "name": "Tomatoes", "price": 40},
    {"id": 5, "name": "Potatoes", "price": 25},
]

cart = []
orders = []


# Home page
@app.route("/")
def home():
    return """
    <h1>ONLINE GROCERY DELIVERY</h1>
    <h2>Welcome to Grocery Store</h2>
    <p>Python Flask Cloud Application</p>
    <a href="/products">View Products</a><br><br>
    <a href="/add_cart/1">Add Rice to Cart</a><br><br>
    <a href="/cart">View Cart</a><br><br>
    <a href="/orders">Place Order</a>
    """


# View all products
@app.route("/products")
def view_products():
    return jsonify({"products": products})


# Add a specific product to cart by ID
@app.route("/add_cart/<int:product_id>")
def add_cart(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if product:
        cart.append(product)
        return jsonify(
            {"message": f"{product['name']} added to cart", "cart": cart}
        )
    return jsonify({"error": "Product not found"}), 404


# View cart
@app.route("/cart")
def view_cart():
    return jsonify({"cart": cart})


# Place order
@app.route("/orders")
def place_order():
    if not cart:
        return jsonify({"message": "Cart is empty"})
    total = sum(item["price"] for item in cart)
    order = {
        "order_id": len(orders) + 1,
        "total": total,
        "status": "Order Confirmed",
    }
    orders.append(order)
    cart.clear()
    return jsonify(order)


# Run application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
