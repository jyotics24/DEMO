"""Database models for the real-time dashboard application."""

from app import db
from datetime import datetime
from uuid import uuid4

class User(db.Model):
    """User model for authentication and tracking."""

    __tablename__ = 'users'

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid4()))
    username = db.Column(db.String(255), unique=True, nullable=False, index=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    events = db.relationship('Event', backref='creator', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<User {self.username}>'

class Event(db.Model):
    """Real-time event model."""

    __tablename__ = 'events'

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid4()))
    title = db.Column(db.String(255), nullable=False, index=True)
    description = db.Column(db.Text)
    event_type = db.Column(db.String(50), nullable=False, index=True)  # system, user, alert
    severity = db.Column(db.String(20), default='info')  # debug, info, warning, error, critical
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=True)
    event_metadata = db.Column(db.JSON, default=dict)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)

    def __repr__(self):
        return f'<Event {self.title} ({self.event_type})>'

    def to_dict(self):
        """Convert event to dictionary for JSON serialization."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'event_type': self.event_type,
            'severity': self.severity,
            'username': self.creator.username if self.creator else 'system',
            'metadata': self.event_metadata,
            'created_at': self.created_at.isoformat()
        }

class Metric(db.Model):
    """Application metrics and performance data."""

    __tablename__ = 'metrics'

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid4()))
    metric_name = db.Column(db.String(255), nullable=False, index=True)
    value = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(50))
    tags = db.Column(db.JSON, default={})
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)

    def __repr__(self):
        return f'<Metric {self.metric_name}: {self.value}>'

    def to_dict(self):
        """Convert metric to dictionary."""
        return {
            'id': self.id,
            'metric_name': self.metric_name,
            'value': self.value,
            'unit': self.unit,
            'tags': self.tags,
            'timestamp': self.timestamp.isoformat()
        }

class Session(db.Model):
    """User session tracking."""

    __tablename__ = 'sessions'

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False, index=True)
    session_token = db.Column(db.String(255), unique=True, nullable=False, index=True)
    ip_address = db.Column(db.String(45))  # IPv4 or IPv6
    user_agent = db.Column(db.String(255))
    is_active = db.Column(db.Boolean, default=True)
    login_at = db.Column(db.DateTime, default=datetime.utcnow)
    logout_at = db.Column(db.DateTime, nullable=True)

    def __repr__(self):
        return f'<Session {self.session_token}>'
