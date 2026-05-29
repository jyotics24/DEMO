"""WSGI entry point for production deployment."""

import os
from app import create_app, socketio

app = create_app(os.environ.get('FLASK_ENV', 'production'))

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=8080, debug=False)
