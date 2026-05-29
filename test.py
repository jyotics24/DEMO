#!/usr/bin/env python3
"""
Simple Flask web application for Docker CI/CD pipeline
Demonstrates containerized Python application deployment
"""

from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    """Home endpoint - returns basic app info"""
    return jsonify({
        'status': 'success',
        'message': 'CI/CD Pipeline Application is running',
        'hostname': socket.gethostname(),
        'environment': os.getenv('ENVIRONMENT', 'development')
    }), 200

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint for load balancer"""
    return jsonify({'status': 'healthy'}), 200

@app.route('/info', methods=['GET'])
def info():
    """Info endpoint - returns application metadata"""
    return jsonify({
        'app_name': 'Docker-Terraform-CICD-App',
        'version': '1.0.0',
        'description': 'CI/CD Pipeline Demo Application',
        'container_id': socket.gethostname()
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=False)
