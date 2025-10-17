"""
Application routes for We Deliver Clark Summit
"""
from flask import render_template, request, redirect, url_for, flash, session, jsonify
from app import app
from config import MERCHANTS, is_valid_zip, get_merchant_by_id, get_item_by_id


def get_cart():
    """Get the current cart from session."""
    return session.get("cart", [])


def calculate_cart_totals(cart):
    """
    Calculate cart totals including delivery fees.
    
    Args:
        cart (list): List of cart items
        
    Returns:
        tuple: (subtotal, delivery_fees, total)
    """
    subtotal = sum(entry["price"] * entry["qty"] for entry in cart)
    
    # Group by merchant to calculate delivery fees
    merchants_in_cart = {entry["merchant_id"] for entry in cart}
    delivery_fees = 0
    
    for merchant_id in merchants_in_cart:
        merchant = get_merchant_by_id(merchant_id)
        if merchant:
            delivery_fees += merchant["delivery_fee"]
    
    return subtotal, delivery_fees, subtotal + delivery_fees

@app.route("/")
def index():
    """
    Homepage with merchant listings.
    
    Returns:
        Rendered template with filtered merchants and cart info
    """
    filter_type = request.args.get("filter", "").strip()
    
    # Apply filter if specified
    if filter_type:
        merchants = [m for m in MERCHANTS if m["type"] == filter_type]
    else:
        merchants = MERCHANTS
    
    cart = get_cart()
    cart_count = len(cart)
    
    return render_template(
        "index.html",
        merchants=merchants,
        filter=filter_type,
        cart_count=cart_count
    )

@app.route("/add_to_cart", methods=["POST"])
def add_to_cart():
    """
    Add an item to the shopping cart.
    
    Form Data:
        merchant_id (int): ID of the merchant
        item_id (str): ID of the item to add
        qty (int, optional): Quantity to add. Defaults to 1.
        
    Returns:
        Redirect: To the homepage with success/error message
    """
    try:
        # Get and validate form data
        merchant_id = int(request.form.get("merchant_id"))
        item_id = request.form.get("item_id")
        qty = int(request.form.get("qty", 1))
        
        # Validate quantity
        if qty < 1 or qty > 20:
            flash("Quantity must be between 1 and 20.", "error")
            return redirect(url_for("index"))
        
        # Find merchant and validate
        merchant = get_merchant_by_id(merchant_id)
        if not merchant:
            flash("Merchant not found.", "error")
            return redirect(url_for("index"))
        
        # Find item and validate
        item = get_item_by_id(merchant_id, item_id)
        if not item:
            flash("Item not found.", "error")
            return redirect(url_for("index"))
        
        # Add item to cart
        cart = get_cart()
        cart.append({
            "merchant_id": merchant_id,
            "merchant_name": merchant["name"],
            "item_id": item_id,
            "item_name": item["name"],
            "price": item["price"],
            "qty": qty
        })
        
        # Update session
        session["cart"] = cart
        
        # Show success message
        flash(
            f"Added {qty}x {item['name']} from {merchant['name']} to cart!",
            "success"
        )
        
        return redirect(url_for("index"))
        
    except (ValueError, TypeError) as e:
        # Log error and show user-friendly message
        app.logger.error(f"Error adding to cart: {e}")
        flash("There was an error processing your request. Please try again.", "error")
        return redirect(url_for("index"))

@app.route("/cart")
def cart():
    """
    Display the shopping cart with all items and order summary.
    
    Returns:
        Rendered template showing the cart contents and order summary
    """
    try:
        cart = get_cart()
        
        # Handle empty cart case
        if not cart:
            return render_template(
                "cart.html",
                cart=[],
                subtotal=0,
                delivery_fees=0,
                total=0
            )
        
        # Calculate order totals
        subtotal, delivery_fees, total = calculate_cart_totals(cart)
        
        return render_template(
            "cart.html",
            cart=cart,
            subtotal=subtotal,
            delivery_fees=delivery_fees,
            total=total
        )
        
    except Exception as e:
        app.logger.error(f"Error displaying cart: {e}")
        flash("There was an error loading your cart. Please try again.", "error")
        return redirect(url_for("index"))

@app.route("/checkout", methods=["POST"])
def checkout():
    """
    Process the checkout form and complete the order.
    
    Validates the form data, checks for minimum order amounts,
    and processes the order if all validations pass.
    
    Form Data:
        name (str): Customer's full name
        address (str): Delivery address
        zipcode (str): Delivery zip code
        
    Returns:
        Rendered template: Order confirmation page on success,
        or redirects back to cart with error messages
    """
    try:
        cart = get_cart()
        
        # Validate cart is not empty
        if not cart:
            flash("Your cart is empty. Please add items before checking out.", "error")
            return redirect(url_for("index"))
        
        # Get and validate form data
        name = request.form.get("name", "").strip()
        address = request.form.get("address", "").strip()
        zipcode = request.form.get("zipcode", "").strip()
        
        # Input validation
        errors = []
        
        # Name validation
        if len(name) < 2:
            errors.append("Name must be at least 2 characters long.")
        
        # Address validation
        if len(address) < 5:
            errors.append("Please provide a complete delivery address.")
        
        # Zip code validation
        if not is_valid_zip(zipcode):
            errors.append("Sorry, delivery is only available within 18411 zip code.")
        
        # Check minimum order amounts per merchant
        merchant_totals = {}
        for entry in cart:
            merchant_id = entry["merchant_id"]
            if merchant_id not in merchant_totals:
                merchant_totals[merchant_id] = 0
            merchant_totals[merchant_id] += entry["price"] * entry["qty"]
        
        # Validate minimum order amounts
        for merchant_id, total in merchant_totals.items():
            merchant = get_merchant_by_id(merchant_id)
            if merchant and total < merchant["min_order"]:
                errors.append(
                    f"Minimum order for {merchant['name']} is ${merchant['min_order']:.2f}. "
                    f"Current: ${total:.2f}"
                )
        
        # If there are validation errors, return to cart
        if errors:
            for error in errors:
                flash(error, "error")
            return redirect(url_for("cart"))
        
        # Calculate order totals
        subtotal, delivery_fees, total = calculate_cart_totals(cart)
        
        # Prepare order data
        order_data = {
            "name": name,
            "address": address,
            "zipcode": zipcode,
            "cart": cart.copy(),
            "subtotal": subtotal,
            "delivery_fees": delivery_fees,
            "total": total,
            "order_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "order_number": f"WD{int(datetime.now().timestamp())}"
        }
        
        # In a production environment, you would save the order to a database here
        # save_order_to_database(order_data)
        
        # Clear the cart after successful order
        session.pop("cart", None)
        
        # Log the order (in production, this would be more sophisticated)
        app.logger.info(f"New order placed: {order_data['order_number']}")
        
        return render_template("confirmation.html", **order_data)
        
    except Exception as e:
        app.logger.error(f"Error during checkout: {e}")
        flash("An unexpected error occurred while processing your order. Please try again.", "error")
        return redirect(url_for("cart"))

@app.errorhandler(404)
def not_found(error):
    """
    Handle 404 Not Found errors.
    
    Args:
        error: The error that was raised
        
    Returns:
        Rendered 404 error page with HTTP 404 status code
    """
    app.logger.warning(f"404 Not Found: {request.url}")
    return render_template(
        "errors/404.html",
        error=error,
        title="Page Not Found",
        message="The page you're looking for doesn't exist."
    ), 404


@app.errorhandler(500)
def server_error(error):
    """
    Handle 500 Internal Server Errors.
    
    Args:
        error: The error that was raised
        
    Returns:
        Rendered 500 error page with HTTP 500 status code
    """
    app.logger.error(f"500 Internal Server Error: {error}", exc_info=True)
    return render_template(
        "errors/500.html",
        error=error,
        title="Something Went Wrong",
        message="We're experiencing some technical difficulties. Please try again later."
    ), 500


@app.errorhandler(403)
def forbidden(error):
    """
    Handle 403 Forbidden errors.
    
    Args:
        error: The error that was raised
        
    Returns:
        Rendered 403 error page with HTTP 403 status code
    """
    app.logger.warning(f"403 Forbidden: {request.url}")
    return render_template(
        "errors/error.html",
        error=error,
        title="Access Denied",
        message="You don't have permission to access this page.",
        status_code=403
    ), 403


@app.errorhandler(400)
def bad_request(error):
    """
    Handle 400 Bad Request errors.
    
    Args:
        error: The error that was raised
        
    Returns:
        Rendered 400 error page with HTTP 400 status code
    """
    app.logger.warning(f"400 Bad Request: {request.url} - {error}")
    return render_template(
        "errors/error.html",
        error=error,
        title="Bad Request",
        message="The server could not understand your request.",
        status_code=400
    ), 400
