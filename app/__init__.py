from flask import Flask, send_from_directory
from flask_cors import CORS
from config import DevelopmentConfig, ProductionConfig
import os
from pathlib import Path

def create_app():
    app = Flask(__name__, 
                static_folder=os.path.join(os.path.dirname(__file__), 'static'),
                template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

    if os.environ.get('FLASK_ENV') == 'production':
        app.config.from_object(ProductionConfig)
    else:
        app.config.from_object(DevelopmentConfig)

    # Enable CORS for all routes
    CORS(app, resources={r"/analyze": {"origins": "*"}})

    # Register blueprints
    from app.routes import main_bp
    app.register_blueprint(main_bp)

    # Serve static files from the built React app
    @app.route('/static/<path:filename>')
    def serve_static(filename):
        return send_from_directory(app.static_folder, filename)

    return app