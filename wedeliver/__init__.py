from flask import Flask
import os

def create_app():
    app = Flask(__name__)
    app.secret_key = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    app.config['SESSION_TYPE'] = 'filesystem'
    
    # Register blueprints
    from . import routes
    app.register_blueprint(routes.bp)
    
    return app
