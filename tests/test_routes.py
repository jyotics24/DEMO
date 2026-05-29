"""Test cases for API routes."""

import json

def test_health_endpoint(client):
    """Test health check endpoint."""
    response = client.get('/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'

def test_index_endpoint(client):
    """Test index/home endpoint."""
    response = client.get('/')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['app_name'] == 'Real-Time Dashboard'

def test_readiness_endpoint(client):
    """Test readiness endpoint."""
    response = client.get('/ready')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'ready'

def test_create_user(client):
    """Test creating a new user."""
    response = client.post(
        '/api/users',
        json={'username': 'newuser', 'email': 'new@example.com'},
        content_type='application/json'
    )
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['username'] == 'newuser'
    assert data['email'] == 'new@example.com'

def test_create_user_duplicate(client, test_user):
    """Test creating duplicate user returns 409."""
    response = client.post(
        '/api/users',
        json={'username': 'testuser', 'email': 'another@example.com'},
        content_type='application/json'
    )
    assert response.status_code == 409

def test_list_users(client, test_user):
    """Test listing users."""
    response = client.get('/api/users')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) > 0
    assert data[0]['username'] == 'testuser'

def test_create_event(client, test_user):
    """Test creating a new event."""
    response = client.post(
        '/api/events',
        json={
            'title': 'New Event',
            'event_type': 'user',
            'severity': 'warning',
            'description': 'Test event',
            'user_id': test_user.id
        },
        content_type='application/json'
    )
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['title'] == 'New Event'

def test_list_events(client, test_event):
    """Test listing events."""
    response = client.get('/api/events')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) > 0

def test_create_metric(client):
    """Test creating a metric."""
    response = client.post(
        '/api/metrics',
        json={'metric_name': 'cpu_usage', 'value': 75.5, 'unit': 'percent'},
        content_type='application/json'
    )
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['metric_name'] == 'cpu_usage'
    assert data['value'] == 75.5

def test_list_metrics(client, test_metric):
    """Test listing metrics."""
    response = client.get('/api/metrics')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) > 0

def test_dashboard_summary(client, test_user, test_event, test_metric):
    """Test dashboard summary endpoint."""
    response = client.get('/api/dashboard/summary')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'user_count' in data
    assert 'event_count' in data
    assert 'metric_count' in data
    assert data['user_count'] >= 1

def test_stats_endpoint(client):
    """Test statistics endpoint."""
    response = client.get('/api/stats')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'users' in data
    assert 'events' in data
    assert 'metrics' in data
