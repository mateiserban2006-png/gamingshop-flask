# GamingShop - Flask Shopping Cart

A small e-commerce web app built with **Python (Flask)**, **Jinja2** templates and **Bootstrap 5**. Visitors can browse a catalogue of gaming products, add them to a shopping cart that is kept in the session, and place an order through a checkout form. Every order is printed to the server console and saved as a JSON file.

![Product page](screenshots/home.jpg)

![Shopping cart](screenshots/cart.jpg)

## Features

- **Product catalogue:** rendered with a Jinja2 `for` loop from the data in `products.py`, as Bootstrap cards with photo thumbnails.
- **Shopping cart:** stored in the Flask session, so it survives page refreshes. Adding a product again increases its quantity. The cart page shows each product's quantity, unit price and subtotal, plus the total, and has a delete button for each product.
- **Cart badge** in the navigation bar, showing how many items are currently in the cart.
- **Checkout form:** shows the order summary with the total, and asks for the customer's name, email, phone, address and payment method (card, bank transfer or cash).
- **Saving orders:** on submit, the order is printed to the Flask console and saved in `orders/` as a JSON file named after the date and time (for example `orders/20260523_010241.json`). Then the cart is emptied.
- **Contact page** with (fictional) company details and a message form.
- **Shared layout:** every page extends `base.html` (Jinja2 `extends` / `block`), so the navigation bar and footer are written once. The current page is highlighted in the menu.

## Routes

| Route | Method | What it does |
|---|---|---|
| `/` | GET | Product catalogue |
| `/cart` | GET | Shopping cart |
| `/cart/add-item?id=<id>` | GET | Adds one unit of a product to the cart |
| `/cart/remove-item?id=<id>` | GET | Removes a product from the cart |
| `/checkout` | GET | Checkout form with the order summary |
| `/checkout` | POST | Places the order (fields: `full_name`, `email`, `phone`, `address`, `payment_method`) |
| `/contact` | GET | Contact page |

## Running it

Requirements: Python 3.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 server.py
```

Then open <http://localhost:5000>.

### With Docker

The image is based on `python:3.11-alpine`:

```bash
docker build -t gamingshop ./
docker run -p 5000:5000 -it gamingshop
```

The server listens on `0.0.0.0`, so it can be reached from outside the container.

## Project structure

```
server.py            Flask app and all the routes
products.py          product data + get_product_by_id()
templates/
  base.html          shared layout: navbar with cart badge, footer
  index.html         product catalogue
  cart.html          shopping cart
  checkout.html      order summary + checkout form
  contact.html       contact page
static/
  css/style.css      custom styles (card hover effect, image sizing)
  images/            product photos
requirements.txt
Dockerfile
```

## Design choices

- **The product data is kept in `products.py`**, separate from the routes, so `server.py` only contains the web logic.
- **The cart is a dictionary `{product_id: quantity}` in the Flask session.** It's simple, needs no database, and stays the same across refreshes. The keys are strings because the session is serialized as JSON.
- **The cart and checkout routes look up each product by id** and compute the subtotals and the total on the server, so the prices always come from the catalogue.
- **The orders are saved as JSON:** a human-readable format that the standard library can write, with no extra dependencies.
- **Bootstrap is loaded from a CDN**, which gives ready-made components (navbar, cards, tables, forms, badges) without writing much CSS from scratch. `style.css` only adds a few custom touches.

## Third-party libraries

- **Flask:** the web framework (routing, sessions, request handling).
- **Jinja2:** the template engine that comes with Flask, used to avoid repeating the HTML.
- **Bootstrap 5:** the CSS/JS framework for the layout and components, loaded from jsDelivr.

## Notes

- The session secret key is hardcoded in `server.py`, and the server runs with `debug=True`. Both are fine for a local demo but would have to change for a real deployment.
- The product photos are only used to illustrate the demo.
