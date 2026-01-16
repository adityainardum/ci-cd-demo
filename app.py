from flask import Flask, render_template_string

app = Flask(__name__)

products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 55000,
        "category": "Electronics",
        "description": "High performance laptop for work and study",
        "image": "https://m.media-amazon.com/images/I/71+gQ9gOTuL._AC_UY327_FMwebp_QL65_.jpg"
    },
    {
        "id": 2,
        "name": "Smartphone",
        "price": 25000,
        "category": "Electronics",
        "description": "Latest Android smartphone with great camera",
        "image": "https://m.media-amazon.com/images/I/616kkUbRg4L._AC_UY327_FMwebp_QL65_.jpg"
    },
    {
        "id": 3,
        "name": "Headphones",
        "price": 3000,
        "category": "Accessories",
        "description": "Noise cancelling wireless headphones",
        "image": "https://m.media-amazon.com/images/I/517lSvEVVsL._AC_UY327_FMwebp_QL65_.jpg "
    },
   
    {
        "id": 5,
        "name": "Backpack",
        "price": 11500,
        "category": "Fashion",
        "description": "Water resistant laptop backpack",
        "image": "https://images-eu.ssl-images-amazon.com/images/I/71w2nGWwTDL._AC_UL330_SR330,330_.jpg"
    }
]

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>E-Commerce App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            background-color: #f4f6f8;
        }
        .navbar {
            background-color: #232f3e;
            padding: 15px;
        }
        .navbar a {
            color: white;
            text-decoration: none;
            margin-right: 20px;
            font-weight: bold;
        }
        .container {
            padding: 30px;
        }
        .products {
            display: flex;
            gap: 20px;
            flex-wrap: wrap;
        }
        .card {
            background: white;
            padding: 15px;
            width: 220px;
            border-radius: 8px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
            text-align: center;
        }
        .card img {
            width: 100%;
            height: 150px;
            object-fit: cover;
            border-radius: 6px;
        }
        .price {
            color: green;
            font-weight: bold;
        }
        .category {
            font-size: 12px;
            color: #555;
        }
        button {
            background-color: #ff9900;
            border: none;
            padding: 10px;
            cursor: pointer;
            width: 100%;
            border-radius: 4px;
            margin-top: 10px;
        }
        button:hover {
            background-color: #e68a00;
        }
    </style>
</head>
<body>

<div class="navbar">
    <a href="/">Home</a>
    <a href="/products">Products</a>
    <a href="/cart">Cart</a>
</div>

<div class="container">
    {% if page == "home" %}
        <h1>Welcome to My E-Commerce Store</h1>
        <p>Shop electronics, fashion & accessories at best prices.</p>

    {% elif page == "products" %}
        <h1>Our Products</h1>
        <div class="products">
            {% for product in products %}
            <div class="card">
                <img src="{{ product.image }}" alt="{{ product.name }}">
                <h3>{{ product.name }}</h3>
                <p class="category">{{ product.category }}</p>
                <p>{{ product.description }}</p>
                <p class="price">₹ {{ product.price }}</p>
                <button>Add to Cart</button>
            </div>
            {% endfor %}
        </div>

    {% elif page == "cart" %}
        <h1>Your Cart</h1>
        <p>Cart functionality coming soon 🚧</p>
    {% endif %}
</div>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE, page="home")

@app.route("/products")
def product_list():
    return render_template_string(HTML_PAGE, page="products", products=products)

@app.route("/cart")
def cart():
    return render_template_string(HTML_PAGE, page="cart")

@app.route("/health")
def health():
    return {"status": "UP"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)