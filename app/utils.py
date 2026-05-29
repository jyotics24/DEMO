"""Utility functions for the application."""

import os
from functools import wraps
from flask import jsonify

def get_env_var(key, default=None):
    """Get environment variable with fallback."""
    return os.environ.get(key, default)

def handle_exceptions(f):
    """Decorator to handle exceptions in routes."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    return decorated_function

def format_response(data, status_code=200):
    """Format response as JSON."""
    return jsonify(data), status_code
