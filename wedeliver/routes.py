from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from . import config
import re
from datetime import datetime, timedelta

bp = Blueprint('main', __name__)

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
        merchant = config.get_merchant_by_id(merchant_id)
        if merchant:
            delivery_fees += merchant["delivery_fee"]
    
    return subtotal, delivery_fees, subtotal + delivery_fees

@bp.route('/')
def index():
    """Homepage with merchant listings."""
    filter_type = request.args.get("filter", "").strip()
    
    # Apply filter if specified
    if filter_type:
        merchants = [m for m in config.MERCHANTS if m["type"].lower() == filter_type.lower()]
    else:
        merchants = config.MERCHANTS
    
    # Calculate cart count for the header
    cart = get_cart()
    cart_count = sum(item['qty'] for item in cart) if cart else 0
    
    return render_template('index.html', 
                         merchants=merchants, 
                         cart_count=cart_count,
                         now=datetime.now())

# Add other routes here...

# Error handlers
@bp.app_errorhandler(404)
def not_found_error(error):
    return render_template('errors/404.html'), 404

@bp.app_errorhandler(500)
def internal_error(error):
    return render_template('errors/500.html'), 500

# Import other route handlers here if needed
