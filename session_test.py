"""
Minimal Flask Session Test App - No Templates Required
Test session persistence without template dependencies
"""
from flask import Flask, request, session, redirect, url_for, flash, jsonify
from flask_session import Session
import os
from datetime import datetime

# Initialize Flask app
app = Flask(__name__)

# Ensure the session directory exists
session_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.flask_session')
os.makedirs(session_dir, exist_ok=True)

# Configure session to use filesystem - FIXED CONFIGURATION
app.config.update(
    SECRET_KEY='dev-key-change-in-production-make-this-random-and-long',
    SESSION_TYPE='filesystem',
    SESSION_FILE_DIR=session_dir,
    SESSION_COOKIE_NAME='wdcs_session',
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=False,
    SESSION_COOKIE_SAMESITE='Lax',
    SESSION_PERMANENT=False,
    SESSION_USE_SIGNER=True,
    SESSION_KEY_PREFIX='wdcs:',
    SESSION_FILE_THRESHOLD=1000,
    SESSION_FILE_MODE=0o600,
)

# Initialize the server-side session
Session(app)

# DEBUG FUNCTIONS
def debug_session_info():
    """Comprehensive session debugging information"""
    debug_info = {
        'timestamp': datetime.now().isoformat(),
        'session_id': getattr(session, 'sid', 'No session ID'),
        'session_data': dict(session),
        'session_permanent': session.permanent,
        'session_modified': session.modified,
        'session_new': getattr(session, 'new', 'N/A'),
        'request_method': request.method,
        'request_path': request.path,
        'cookies': dict(request.cookies),
        'session_cookie_name': app.config.get('SESSION_COOKIE_NAME', 'session'),
        'session_type': app.config.get('SESSION_TYPE', 'Not set'),
        'session_file_dir': app.config.get('SESSION_FILE_DIR', 'Not set')
    }
    
    print("=" * 50)
    print("SESSION DEBUG INFO")
    print("=" * 50)
    for key, value in debug_info.items():
        print(f"{key}: {value}")
    print("=" * 50)
    
    return debug_info

def check_session_directory():
    """Check session directory permissions and contents"""
    session_dir = app.config.get('SESSION_FILE_DIR', './.flask_session/')
    
    print(f"\nSESSION DIRECTORY CHECK: {session_dir}")
    print("-" * 40)
    
    if os.path.exists(session_dir):
        print(f"✓ Directory exists: {session_dir}")
        
        # Check permissions
        try:
            test_file = os.path.join(session_dir, 'test_write.tmp')
            with open(test_file, 'w') as f:
                f.write('test')
            os.remove(test_file)
            print("✓ Write permissions OK")
        except Exception as e:
            print(f"✗ Write permission error: {e}")
        
        # List session files
        try:
            files = os.listdir(session_dir)
            print(f"✓ Session files count: {len(files)}")
            for i, file in enumerate(files[:5]):
                file_path = os.path.join(session_dir, file)
                size = os.path.getsize(file_path)
                mtime = datetime.fromtimestamp(os.path.getmtime(file_path))
                print(f"  {i+1}. {file} (size: {size}b, modified: {mtime})")
            if len(files) > 5:
                print(f"  ... and {len(files) - 5} more files")
        except Exception as e:
            print(f"✗ Error listing files: {e}")
    else:
        print(f"✗ Directory does not exist: {session_dir}")

# SIMPLE HTML RESPONSES (NO TEMPLATES NEEDED)
@app.route('/')
def index():
    """Homepage - Simple HTML response"""
    cart_count = len(session.get('cart', []))
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Session Test App</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            .button {{ padding: 10px 20px; margin: 10px; background: #007bff; color: white; text-decoration: none; border-radius: 5px; }}
            .info {{ background: #f8f9fa; padding: 20px; border-radius: 5px; margin: 20px 0; }}
        </style>
    </head>
    <body>
        <h1>Flask Session Test App</h1>
        <div class="info">
            <p><strong>Cart Items:</strong> {cart_count}</p>
            <p><strong>Session Data:</strong> {dict(session)}</p>
        </div>
        
        <h2>Test Session Functionality</h2>
        <a href="/test-session" class="button">Set Test Session Data</a>
        <a href="/check-session" class="button">Check Session Data</a>
        
        <h2>Test Cart Functionality</h2>
        <form method="POST" action="/add_to_cart" style="margin: 20px 0;">
            <input type="hidden" name="merchant_id" value="1">
            <input type="hidden" name="item_id" value="pizza1">
            <input type="hidden" name="quantity" value="1">
            <button type="submit" class="button">Add Test Item to Cart</button>
        </form>
        
        <a href="/cart" class="button">View Cart ({cart_count} items)</a>
        <a href="/clear-cart" class="button">Clear Cart</a>
        
        <h2>Debug Information</h2>
        <a href="/debug" class="button">Show Debug Info</a>
    </body>
    </html>
    """
    return html

@app.route('/test-session')
def test_session():
    """Test route to verify session functionality"""
    session['test'] = 'working'
    session['timestamp'] = datetime.now().isoformat()
    session.modified = True
    
    debug_session_info()
    check_session_directory()
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head><title>Session Test</title></head>
    <body style="font-family: Arial, sans-serif; margin: 40px;">
        <h1>Session Test Data Set</h1>
        <p><strong>Test Value:</strong> {session.get('test')}</p>
        <p><strong>Timestamp:</strong> {session.get('timestamp')}</p>
        <p><strong>Session ID:</strong> {getattr(session, 'sid', 'N/A')}</p>
        <p><a href="/check-session">Check if data persists</a></p>
        <p><a href="/">Back to Home</a></p>
    </body>
    </html>
    """
    return html

@app.route('/check-session')
def check_session_route():
    """Check if session data persists"""
    debug_session_info()
    
    test_value = session.get('test', 'NOT FOUND')
    timestamp = session.get('timestamp', 'NOT FOUND')
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head><title>Session Check</title></head>
    <body style="font-family: Arial, sans-serif; margin: 40px;">
        <h1>Session Persistence Check</h1>
        <p><strong>Test Value:</strong> {test_value}</p>
        <p><strong>Timestamp:</strong> {timestamp}</p>
        <p><strong>Status:</strong> {'✓ Session Working!' if test_value == 'working' else '✗ Session Not Working'}</p>
        <p><a href="/test-session">Set new test data</a></p>
        <p><a href="/">Back to Home</a></p>
    </body>
    </html>
    """
    return html

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    """Add an item to the shopping cart - TEST VERSION."""
    try:
        print("\n" + "="*50)
        print("DEBUG: Entering add_to_cart route")
        
        debug_session_info()
        check_session_directory()
        
        merchant_id = int(request.form.get('merchant_id', 1))
        item_id = request.form.get('item_id', 'test_item')
        quantity = int(request.form.get('quantity', 1))
        
        print(f"DEBUG: Processing - merchant_id: {merchant_id}, item_id: {item_id}, quantity: {quantity}")
        
        # Initialize cart if it doesn't exist
        if 'cart' not in session:
            print("DEBUG: Initializing new cart in session")
            session['cart'] = []
        
        # Create test cart item
        cart_item = {
            'merchant_id': merchant_id,
            'merchant_name': 'Test Restaurant',
            'item_id': item_id,
            'name': 'Test Pizza',
            'price': 12.99,
            'qty': quantity,
            'timestamp': datetime.now().isoformat()
        }
        
        # Get current cart
        cart = list(session.get('cart', []))
        cart.append(cart_item)
        
        # Update session
        session['cart'] = cart
        session.modified = True
        
        print(f"DEBUG: Cart after update: {session['cart']}")
        print(f"DEBUG: Session modified flag: {session.modified}")
        
        return redirect(url_for('index'))
        
    except Exception as e:
        import traceback
        print(f"ERROR in add_to_cart: {str(e)}")
        print("Traceback:")
        print(traceback.format_exc())
        return f"Error: {str(e)}"

@app.route('/cart')
def cart():
    """Display the shopping cart - TEST VERSION."""
    try:
        print("\n" + "="*50)
        print("DEBUG: Entering cart route")
        
        debug_session_info()
        check_session_directory()
        
        cart_items = session.get('cart', [])
        
        print(f"DEBUG: Retrieved cart items: {len(cart_items)} items")
        print(f"DEBUG: Cart contents: {cart_items}")
        
        if not cart_items:
            html = """
            <!DOCTYPE html>
            <html>
            <head><title>Cart - Empty</title></head>
            <body style="font-family: Arial, sans-serif; margin: 40px;">
                <h1>Your Cart is Empty</h1>
                <p><a href="/">Back to Home</a></p>
            </body>
            </html>
            """
            return html
        
        # Generate cart HTML
        cart_html = ""
        total = 0
        for i, item in enumerate(cart_items):
            item_total = item['price'] * item['qty']
            total += item_total
            cart_html += f"""
            <tr>
                <td>{item['name']}</td>
                <td>${item['price']:.2f}</td>
                <td>{item['qty']}</td>
                <td>${item_total:.2f}</td>
                <td>{item['timestamp']}</td>
            </tr>
            """
        
        html = f"""
        <!DOCTYPE html>
        <html>
        <head><title>Shopping Cart</title></head>
        <body style="font-family: Arial, sans-serif; margin: 40px;">
            <h1>Shopping Cart ({len(cart_items)} items)</h1>
            <table border="1" cellpadding="10" style="border-collapse: collapse;">
                <tr>
                    <th>Item</th>
                    <th>Price</th>
                    <th>Qty</th>
                    <th>Total</th>
                    <th>Added</th>
                </tr>
                {cart_html}
                <tr style="font-weight: bold;">
                    <td colspan="3">Total:</td>
                    <td>${total:.2f}</td>
                    <td></td>
                </tr>
            </table>
            <p><a href="/">Back to Home</a></p>
            <p><a href="/clear-cart">Clear Cart</a></p>
        </body>
        </html>
        """
        return html
        
    except Exception as e:
        print(f"ERROR in cart route: {str(e)}")
        import traceback
        print(traceback.format_exc())
        return f"Error loading cart: {str(e)}"

@app.route('/clear-cart')
def clear_cart():
    """Clear the shopping cart"""
    session.pop('cart', None)
    session.modified = True
    return redirect(url_for('index'))

@app.route('/debug')
def debug():
    """Show debug information"""
    debug_session_info()
    check_session_directory()
    
    # Get session info
    session_info = {
        'session_data': dict(session),
        'session_id': getattr(session, 'sid', 'N/A'),
        'session_permanent': session.permanent,
        'session_modified': session.modified,
        'cookies': dict(request.cookies),
        'config': {k: v for k, v in app.config.items() if k.startswith('SESSION_')}
    }
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head><title>Debug Info</title></head>
    <body style="font-family: Arial, sans-serif; margin: 40px;">
        <h1>Debug Information</h1>
        <pre style="background: #f8f9fa; padding: 20px; border-radius: 5px; overflow-x: auto;">
{session_info}
        </pre>
        <p><a href="/">Back to Home</a></p>
    </body>
    </html>
    """
    return html

if __name__ == "__main__":
    print("\n" + "="*50)
    print("FLASK SESSION CONFIGURATION")
    print("="*50)
    for key, value in app.config.items():
        if key.startswith('SESSION_'):
            print(f"{key}: {value}")
    print("="*50)
    
    app.run(host="0.0.0.0", port=5000, debug=True)