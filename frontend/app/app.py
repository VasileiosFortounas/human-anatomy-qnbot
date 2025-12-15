# frontend/app/app.py
from flask import Flask

# Function to create and configure the Flask app
def create_app():
    # Initialize Flask
    app = Flask(__name__, 
                template_folder='../templates',  # Flask looks here for HTML files
                static_folder='../static')      # Flask looks here for CSS/JS files

    # Since this app is simple, we configure the folders directly. 
    # For larger apps, config should be loaded here.
    
    # Import and register the routes
    from frontend.app import routes
    app.register_blueprint(routes.bp)

    return app