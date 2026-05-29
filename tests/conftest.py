"""Pytest configuration and fixtures."""

import pytest
import os
from app import create_app, db
from app.models import User, Event, Metric

@pytest.fixture
def app():
    """Create application for testing."""
    app = create_app('testing')

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """Test client."""
    return app.test_client()

@pytest.fixture
def runner(app):
    """CLI runner."""
    return app.test_cli_runner()

@pytest.fixture
def test_user(app):
    """Create test user."""
    user = User(username='testuser', email='test@example.com')
    db.session.add(user)
    db.session.commit()
    return user

@pytest.fixture
def test_event(app, test_user):
    """Create test event."""
    event = Event(
        title='Test Event',
        event_type='test',
        severity='info',
        user_id=test_user.id
    )
    db.session.add(event)
    db.session.commit()
    return event

@pytest.fixture
def test_metric(app):
    """Create test metric."""
    metric = Metric(metric_name='test_metric', value=42.0, unit='count')
    db.session.add(metric)
    db.session.commit()
    return metric
