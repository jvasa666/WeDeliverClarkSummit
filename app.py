from flask import Flask, render_template
from config import MERCHANTS

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', merchants=MERCHANTS)

@app.route('/cart')
def cart():
    return render_template('cart.html', merchants=MERCHANTS)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)