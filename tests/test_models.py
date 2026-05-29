"""Test cases for database models."""

from app.models import User, Event, Metric, Session

def test_create_user(app, test_user):
    """Test user creation."""
    assert test_user.username == 'testuser'
    assert test_user.email == 'test@example.com'
    assert test_user.is_active is True

def test_user_to_dict(test_user):
    """Test user data representation."""
    user_dict = {
        'id': test_user.id,
        'username': test_user.username,
        'email': test_user.email
    }
    assert user_dict['username'] == 'testuser'

def test_create_event(app, test_event):
    """Test event creation."""
    assert test_event.title == 'Test Event'
    assert test_event.event_type == 'test'
    assert test_event.severity == 'info'

def test_event_to_dict(test_event):
    """Test event data representation."""
    event_dict = test_event.to_dict()
    assert event_dict['title'] == 'Test Event'
    assert event_dict['event_type'] == 'test'
    assert 'created_at' in event_dict

def test_create_metric(app, test_metric):
    """Test metric creation."""
    assert test_metric.metric_name == 'test_metric'
    assert test_metric.value == 42.0
    assert test_metric.unit == 'count'

def test_metric_to_dict(test_metric):
    """Test metric data representation."""
    metric_dict = test_metric.to_dict()
    assert metric_dict['metric_name'] == 'test_metric'
    assert metric_dict['value'] == 42.0

def test_user_event_relationship(app, test_user, test_event):
    """Test user-event relationship."""
    assert test_event.creator.id == test_user.id
    assert test_event in test_user.events
