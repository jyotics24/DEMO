"""Socket.io event handlers for real-time communication."""

from flask_socketio import emit, join_room, leave_room
from app import socketio, db
from app.models import Event, Metric
import logging

logger = logging.getLogger(__name__)

# Track connected users
connected_users = {}

def register_events(socketio_instance):
    """Register all Socket.io event handlers."""

    @socketio_instance.on('connect')
    def handle_connect():
        """Handle client connection."""
        from flask import request
        client_id = request.sid
        connected_users[client_id] = {'connected_at': None}
        logger.info(f'Client {client_id} connected')
        emit('connection_response', {
            'status': 'connected',
            'client_id': client_id
        })

    @socketio_instance.on('disconnect')
    def handle_disconnect():
        """Handle client disconnection."""
        from flask import request
        client_id = request.sid
        if client_id in connected_users:
            del connected_users[client_id]
        logger.info(f'Client {client_id} disconnected')

    @socketio_instance.on('subscribe_events')
    def handle_subscribe_events(data):
        """Subscribe to event broadcasts."""
        from flask import request
        room = 'events_room'
        join_room(room)
        logger.info(f'Client {request.sid} subscribed to events')
        emit('subscribed', {'room': room})

    @socketio_instance.on('subscribe_metrics')
    def handle_subscribe_metrics(data):
        """Subscribe to metric broadcasts."""
        from flask import request
        room = 'metrics_room'
        join_room(room)
        logger.info(f'Client {request.sid} subscribed to metrics')
        emit('subscribed', {'room': room})

    @socketio_instance.on('broadcast_event')
    def handle_broadcast_event(data):
        """Broadcast a new event to all connected clients."""
        try:
            event = Event(
                title=data.get('title'),
                description=data.get('description'),
                event_type=data.get('event_type', 'user'),
                severity=data.get('severity', 'info'),
                metadata=data.get('metadata', {})
            )
            db.session.add(event)
            db.session.commit()

            socketio_instance.emit('new_event', event.to_dict(), room='events_room')
            logger.info(f'Event broadcast: {event.title}')
        except Exception as e:
            logger.error(f'Error broadcasting event: {str(e)}')
            emit('error', {'message': str(e)})

    @socketio_instance.on('broadcast_metric')
    def handle_broadcast_metric(data):
        """Broadcast a new metric to all connected clients."""
        try:
            metric = Metric(
                metric_name=data.get('metric_name'),
                value=float(data.get('value')),
                unit=data.get('unit'),
                tags=data.get('tags', {})
            )
            db.session.add(metric)
            db.session.commit()

            socketio_instance.emit('new_metric', metric.to_dict(), room='metrics_room')
            logger.info(f'Metric broadcast: {metric.metric_name}')
        except Exception as e:
            logger.error(f'Error broadcasting metric: {str(e)}')
            emit('error', {'message': str(e)})

    @socketio_instance.on('ping')
    def handle_ping():
        """Respond to ping for connection monitoring."""
        emit('pong', {'timestamp': None})

    @socketio_instance.on('get_connected_users')
    def handle_get_connected_users():
        """Get count of connected users."""
        emit('user_count', {'count': len(connected_users)})
