"""
Flask Application Factory and Configuration

This module initializes the Flask application with all extensions
and blueprints for the real-time dashboard system.
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_socketio import SocketIO
from flask_cors import CORS
from app.config import config_by_name
import logging

db = SQLAlchemy()
socketio = SocketIO()

def create_app(config_name='development'):
    """Create and configure the Flask application."""
    app = Flask(__name__)

    # Load configuration
    app.config.from_object(config_by_name[config_name])

    # Initialize extensions
    db.init_app(app)
    socketio.init_app(app, cors_allowed_origins="*")
    CORS(app)

    # Register blueprints
    from app.routes import api_bp, health_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(health_bp)

    # Register Socket.io event handlers
    from app.events import register_events
    register_events(socketio)

    # Configure logging
    if not app.debug:
        handler = logging.StreamHandler()
        handler.setLevel(logging.INFO)
        app.logger.addHandler(handler)

    # Create database tables
    with app.app_context():
        db.create_all()

    return app

def create_socketio():
    """Return the socketio instance for use in standalone context."""
    return socketio
