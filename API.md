# API Documentation

## Base URL
- **Development**: `http://localhost:8080`
- **Production**: `http://{ALB_DNS_NAME}`

## Response Format
All responses are JSON with standard HTTP status codes.

```json
{
  "status": "success",
  "data": {},
  "timestamp": "2024-05-29T10:30:00Z"
}
```

---

## Health & Status Endpoints

### Health Check
- **Endpoint**: `GET /health`
- **Description**: Basic health check for load balancers
- **Response**: 200 OK
```json
{
  "status": "healthy",
  "timestamp": "2024-05-29T10:30:00Z"
}
```

### Readiness Check
- **Endpoint**: `GET /ready`
- **Description**: Full health check including database connectivity
- **Response**: 200 OK or 503 Service Unavailable
```json
{
  "status": "ready",
  "timestamp": "2024-05-29T10:30:00Z"
}
```

### Application Info
- **Endpoint**: `GET /`
- **Description**: Get application information
- **Response**: 200 OK
```json
{
  "app_name": "Real-Time Dashboard",
  "version": "1.0.0",
  "status": "running",
  "timestamp": "2024-05-29T10:30:00Z"
}
```

---

## User Endpoints

### List Users
- **Endpoint**: `GET /api/users`
- **Description**: Get all active users
- **Query Parameters**: None
- **Response**: 200 OK
```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "username": "jdoe",
    "email": "john@example.com",
    "created_at": "2024-05-29T10:30:00Z"
  }
]
```

### Create User
- **Endpoint**: `POST /api/users`
- **Content-Type**: `application/json`
- **Request Body**:
```json
{
  "username": "newuser",
  "email": "new@example.com"
}
```
- **Response**: 201 Created
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "username": "newuser",
  "email": "new@example.com",
  "created_at": "2024-05-29T10:30:00Z"
}
```

---

## Event Endpoints

### List Events
- **Endpoint**: `GET /api/events`
- **Query Parameters**:
  - `limit` (int, default: 50) - Number of events to return
  - `type` (string) - Filter by event type (system, user, alert)
  - `severity` (string) - Filter by severity (debug, info, warning, error, critical)
- **Response**: 200 OK
```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "User Login",
    "description": "User jdoe logged in",
    "event_type": "user",
    "severity": "info",
    "username": "jdoe",
    "metadata": {},
    "created_at": "2024-05-29T10:30:00Z"
  }
]
```

### Create Event
- **Endpoint**: `POST /api/events`
- **Content-Type**: `application/json`
- **Request Body**:
```json
{
  "title": "Server Restart",
  "description": "Application server restarted",
  "event_type": "system",
  "severity": "warning",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "metadata": {"duration": 120}
}
```
- **Response**: 201 Created

---

## Metric Endpoints

### List Metrics
- **Endpoint**: `GET /api/metrics`
- **Query Parameters**:
  - `limit` (int, default: 100) - Number of metrics to return
  - `name` (string) - Filter by metric name
  - `hours` (int, default: 1) - Time range in hours
- **Response**: 200 OK
```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "metric_name": "cpu_usage",
    "value": 75.5,
    "unit": "percent",
    "tags": {"host": "server-01"},
    "timestamp": "2024-05-29T10:30:00Z"
  }
]
```

### Create Metric
- **Endpoint**: `POST /api/metrics`
- **Content-Type**: `application/json`
- **Request Body**:
```json
{
  "metric_name": "memory_usage",
  "value": 2048,
  "unit": "MB",
  "tags": {"host": "server-01", "region": "us-east-1"}
}
```
- **Response**: 201 Created

---

## Dashboard Endpoints

### Dashboard Summary
- **Endpoint**: `GET /api/dashboard/summary`
- **Description**: Get summary statistics for dashboard
- **Response**: 200 OK
```json
{
  "user_count": 42,
  "event_count": 1250,
  "metric_count": 5000,
  "recent_events": [...],
  "timestamp": "2024-05-29T10:30:00Z"
}
```

### Application Statistics
- **Endpoint**: `GET /api/stats`
- **Description**: Get basic application statistics
- **Response**: 200 OK
```json
{
  "users": 42,
  "events": 1250,
  "metrics": 5000,
  "timestamp": "2024-05-29T10:30:00Z"
}
```

---

## WebSocket Events (Socket.io)

### Client Events

#### Subscribe to Events
```javascript
socket.emit('subscribe_events');
```

#### Subscribe to Metrics
```javascript
socket.emit('subscribe_metrics');
```

#### Broadcast Event
```javascript
socket.emit('broadcast_event', {
  title: 'New Event',
  description: 'Description here',
  event_type: 'user',
  severity: 'info'
});
```

#### Broadcast Metric
```javascript
socket.emit('broadcast_metric', {
  metric_name: 'cpu_usage',
  value: 75.5,
  unit: 'percent',
  tags: {host: 'server-01'}
});
```

### Server Events

#### Connection Response
```javascript
socket.on('connection_response', (data) => {
  console.log('Connected:', data.client_id);
});
```

#### New Event Broadcast
```javascript
socket.on('new_event', (event) => {
  console.log('New event:', event);
});
```

#### New Metric Broadcast
```javascript
socket.on('new_metric', (metric) => {
  console.log('New metric:', metric);
});
```

---

## Error Handling

### Error Response Format
```json
{
  "error": "Error message describing what went wrong"
}
```

### Common Status Codes
- `200` - OK
- `201` - Created
- `400` - Bad Request (missing required fields)
- `409` - Conflict (duplicate resource)
- `500` - Internal Server Error
- `503` - Service Unavailable (database down)

---

## Rate Limiting
Currently not implemented. Recommended for production.

## Authentication
Currently not implemented. Recommended for production with JWT tokens.

## CORS
Enabled for all origins in development. Configure in production.
