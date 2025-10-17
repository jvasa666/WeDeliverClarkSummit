"""
Configuration and data for We Deliver Clark Summit
"""
import re

# Merchant data with enhanced information
MERCHANTS = [
    {
        "id": 1,
        "type": "Restaurant",
        "name": "Summit Grill & Tavern",
        "rating": 4.5,
        "delivery_time": "25-35 min",
        "min_order": 15.00,
        "delivery_fee": 2.99,
        "image": "🍔",
        "items": [
            {"id": "r1i1", "name": "Summit Signature Burger", 
             "desc": "Angus beef, aged cheddar, bacon, brioche bun", 
             "price": 14.95, "category": "Burgers"},
            {"id": "r1i2", "name": "Truffle Parmesan Fries", 
             "desc": "Hand-cut fries with truffle oil & parmesan", 
             "price": 6.50, "category": "Sides"},
            {"id": "r1i3", "name": "Buffalo Chicken Wings", 
             "desc": "8 pieces with celery & blue cheese", 
             "price": 12.95, "category": "Appetizers"},
            {"id": "r1i4", "name": "Caesar Salad", 
             "desc": "Romaine, croutons, parmesan, house caesar", 
             "price": 9.95, "category": "Salads"}
        ]
    },
    # Other merchants will be added here
]

def is_valid_zip(zipcode):
    """Validate zip code for Clark Summit delivery area"""
    return re.fullmatch(r"18411(\s*|\s*-\d{4})?", zipcode.strip()) if zipcode else False

def get_merchant_by_id(merchant_id):
    """Get merchant by ID"""
    return next((m for m in MERCHANTS if m["id"] == merchant_id), None)

def get_item_by_id(merchant_id, item_id):
    """Get item by merchant ID and item ID"""
    merchant = get_merchant_by_id(merchant_id)
    if not merchant:
        return None
    return next((i for i in merchant["items"] if i["id"] == item_id), None)