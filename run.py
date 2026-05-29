#!/usr/bin/env python3
"""Development server entry point."""

import os
from app import create_app, socketio

if __name__ == '__main__':
    app = create_app(os.environ.get('FLASK_ENV', 'development'))
    socketio.run(app, host='0.0.0.0', port=8080, debug=True)
