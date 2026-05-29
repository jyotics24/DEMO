"""API routes for the dashboard application."""

from flask import Blueprint, jsonify, request
from app import db
from app.models import User, Event, Metric
from sqlalchemy import text
from datetime import datetime, timedelta
import logging

api_bp = Blueprint('api', __name__)
health_bp = Blueprint('health', __name__)

logger = logging.getLogger(__name__)

# ============== Health Endpoints ==============

@health_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint for load balancers and monitoring."""
    return jsonify({'status': 'healthy', 'timestamp': datetime.utcnow().isoformat()}), 200

@health_bp.route('/ready', methods=['GET'])
def readiness_check():
    """Readiness check - includes database connectivity."""
    try:
        db.session.execute(text('SELECT 1'))
        return jsonify({'status': 'ready', 'timestamp': datetime.utcnow().isoformat()}), 200
    except Exception as e:
        logger.error(f'Readiness check failed: {str(e)}')
        return jsonify({'status': 'not_ready', 'error': str(e)}), 503

@health_bp.route('/', methods=['GET'])
def index():
    """Root endpoint - returns application info."""
    return jsonify({
        'app_name': 'Real-Time Dashboard',
        'version': '1.0.0',
        'status': 'running',
        'timestamp': datetime.utcnow().isoformat()
    }), 200

# ============== User Endpoints ==============

@api_bp.route('/users', methods=['GET'])
def list_users():
    """Get all active users."""
    try:
        users = User.query.filter_by(is_active=True).all()
        return jsonify([{
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'created_at': user.created_at.isoformat()
        } for user in users]), 200
    except Exception as e:
        logger.error(f'Error listing users: {str(e)}')
        return jsonify({'error': str(e)}), 500

@api_bp.route('/users', methods=['POST'])
def create_user():
    """Create a new user."""
    try:
        data = request.get_json()

        if not data or 'username' not in data or 'email' not in data:
            return jsonify({'error': 'username and email are required'}), 400

        if User.query.filter_by(username=data['username']).first():
            return jsonify({'error': 'Username already exists'}), 409

        user = User(
            username=data['username'],
            email=data['email']
        )
        db.session.add(user)
        db.session.commit()

        return jsonify({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'created_at': user.created_at.isoformat()
        }), 201
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error creating user: {str(e)}')
        return jsonify({'error': str(e)}), 500

# ============== Event Endpoints ==============

@api_bp.route('/events', methods=['GET'])
def list_events():
    """Get recent events with optional filtering."""
    try:
        limit = request.args.get('limit', 50, type=int)
        event_type = request.args.get('type', None)
        severity = request.args.get('severity', None)

        query = Event.query.order_by(Event.created_at.desc())

        if event_type:
            query = query.filter_by(event_type=event_type)
        if severity:
            query = query.filter_by(severity=severity)

        events = query.limit(limit).all()

        return jsonify([event.to_dict() for event in events]), 200
    except Exception as e:
        logger.error(f'Error listing events: {str(e)}')
        return jsonify({'error': str(e)}), 500

@api_bp.route('/events', methods=['POST'])
def create_event():
    """Create a new event."""
    try:
        data = request.get_json()

        if not data or 'title' not in data or 'event_type' not in data:
            return jsonify({'error': 'title and event_type are required'}), 400

        event = Event(
            title=data['title'],
            description=data.get('description'),
            event_type=data['event_type'],
            severity=data.get('severity', 'info'),
            user_id=data.get('user_id'),
            event_metadata=data.get('metadata', {})
        )
        db.session.add(event)
        db.session.commit()

        return jsonify(event.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error creating event: {str(e)}')
        return jsonify({'error': str(e)}), 500

# ============== Metric Endpoints ==============

@api_bp.route('/metrics', methods=['GET'])
def list_metrics():
    """Get recent metrics."""
    try:
        limit = request.args.get('limit', 100, type=int)
        metric_name = request.args.get('name', None)
        hours = request.args.get('hours', 1, type=int)

        since = datetime.utcnow() - timedelta(hours=hours)
        query = Metric.query.filter(Metric.timestamp >= since)

        if metric_name:
            query = query.filter_by(metric_name=metric_name)

        metrics = query.order_by(Metric.timestamp.desc()).limit(limit).all()

        return jsonify([metric.to_dict() for metric in metrics]), 200
    except Exception as e:
        logger.error(f'Error listing metrics: {str(e)}')
        return jsonify({'error': str(e)}), 500

@api_bp.route('/metrics', methods=['POST'])
def create_metric():
    """Record a new metric."""
    try:
        data = request.get_json()

        if not data or 'metric_name' not in data or 'value' not in data:
            return jsonify({'error': 'metric_name and value are required'}), 400

        metric = Metric(
            metric_name=data['metric_name'],
            value=float(data['value']),
            unit=data.get('unit'),
            tags=data.get('tags', {})
        )
        db.session.add(metric)
        db.session.commit()

        return jsonify(metric.to_dict()), 201
    except ValueError:
        return jsonify({'error': 'value must be a number'}), 400
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error creating metric: {str(e)}')
        return jsonify({'error': str(e)}), 500

# ============== Dashboard Endpoints ==============

@api_bp.route('/dashboard/summary', methods=['GET'])
def dashboard_summary():
    """Get dashboard summary statistics."""
    try:
        user_count = User.query.filter_by(is_active=True).count()
        event_count = Event.query.count()
        metric_count = Metric.query.count()

        # Recent events
        recent_events = Event.query.order_by(Event.created_at.desc()).limit(5).all()

        return jsonify({
            'user_count': user_count,
            'event_count': event_count,
            'metric_count': metric_count,
            'recent_events': [event.to_dict() for event in recent_events],
            'timestamp': datetime.utcnow().isoformat()
        }), 200
    except Exception as e:
        logger.error(f'Error getting dashboard summary: {str(e)}')
        return jsonify({'error': str(e)}), 500

@api_bp.route('/stats', methods=['GET'])
def application_stats():
    """Get application statistics."""
    return jsonify({
        'users': User.query.count(),
        'events': Event.query.count(),
        'metrics': Metric.query.count(),
        'timestamp': datetime.utcnow().isoformat()
    }), 200
