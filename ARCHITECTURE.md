# Real-Time Dashboard - Architecture Guide

## System Overview

The Real-Time Dashboard is a production-ready, scalable application featuring:
- **Real-time WebSocket communication** with Socket.io
- **Microservices-ready** architecture with containerization
- **High-availability** infrastructure on AWS
- **Comprehensive monitoring** and logging

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                         │
│         Web Browser (HTML5 + Socket.io Client)              │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP / WebSocket
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                   LOAD BALANCER LAYER                       │
│           AWS Application Load Balancer (ALB)               │
│        - Health checks every 30 seconds                     │
│        - Distributes traffic across availability zones      │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        ▼            ▼            ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│   ECS Task   │ │   ECS Task   │ │   ECS Task   │
│  (Flask App) │ │  (Flask App) │ │  (Flask App) │
│  Container 1 │ │  Container 2 │ │  Container N │
└──────┬───────┘ └──────┬───────┘ └──────┬───────┘
       │                │                │
       └────────────────┼────────────────┘
                        │
        ┌───────────────┼───────────────┐
        │               │               │
        ▼               ▼               ▼
    ┌─────────┐  ┌──────────────┐  ┌──────────────┐
    │PostgreSQL│  │    Redis     │  │  CloudWatch  │
    │Database  │  │    Cache     │  │   Logs/      │
    │(RDS)     │  │ (ElastiCache)│  │   Metrics    │
    └─────────┘  └──────────────┘  └──────────────┘
```

## Technology Stack

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with flexbox/grid
- **JavaScript** - Socket.io client library
- **Socket.io** - Real-time bidirectional communication

### Backend
- **Flask** - Micro web framework
- **Flask-SQLAlchemy** - ORM for database operations
- **Flask-SocketIO** - WebSocket support
- **Gunicorn** - WSGI HTTP server
- **PostgreSQL** - Relational database
- **Redis** - In-memory cache and pub/sub

### Infrastructure (AWS)
- **VPC** - Virtual Private Cloud for network isolation
- **RDS** - Managed PostgreSQL database
- **ElastiCache** - Managed Redis cluster
- **ECS Fargate** - Serverless container orchestration
- **ALB** - Application Load Balancer
- **CloudWatch** - Monitoring, logging, and alarms
- **IAM** - Identity and access management

### DevOps & CI/CD
- **Docker** - Container platform
- **Docker Compose** - Multi-container orchestration (local dev)
- **Terraform** - Infrastructure as Code
- **Jenkins** - CI/CD automation
- **pytest** - Testing framework
- **pylint, black, flake8** - Code quality tools

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id VARCHAR(36) PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP NOT NULL
);
```

### Events Table
```sql
CREATE TABLE events (
    id VARCHAR(36) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    event_type VARCHAR(50) NOT NULL,
    severity VARCHAR(20) DEFAULT 'info',
    user_id VARCHAR(36) FOREIGN KEY,
    metadata JSON DEFAULT {},
    created_at TIMESTAMP NOT NULL
);
```

### Metrics Table
```sql
CREATE TABLE metrics (
    id VARCHAR(36) PRIMARY KEY,
    metric_name VARCHAR(255) NOT NULL,
    value FLOAT NOT NULL,
    unit VARCHAR(50),
    tags JSON DEFAULT {},
    timestamp TIMESTAMP NOT NULL
);
```

## Real-Time Features

### Socket.io Events

**Client → Server:**
- `subscribe_events` - Subscribe to event broadcasts
- `subscribe_metrics` - Subscribe to metric broadcasts
- `broadcast_event` - Create and broadcast a new event
- `broadcast_metric` - Record and broadcast a metric
- `ping` - Connection monitoring

**Server → Client:**
- `connection_response` - Confirm connection establishment
- `new_event` - Broadcast new event to subscribers
- `new_metric` - Broadcast new metric to subscribers
- `pong` - Response to ping
- `user_count` - Current connected users count

## Data Flow

1. **Event Creation**
   - Client submits form → Flask route `/api/events` POST
   - Event saved to PostgreSQL
   - Socket.io event broadcast to all connected clients
   - Real-time update in dashboard

2. **Metrics Recording**
   - External system sends POST to `/api/metrics`
   - Metric saved to PostgreSQL
   - Socket.io broadcast to metrics subscribers
   - Real-time graph update in dashboard

3. **Health Checks**
   - ALB pings `/health` every 30s
   - ECS monitors container status
   - CloudWatch tracks application metrics
   - Alarms trigger on threshold violations

## Deployment Strategy

### Development
- Local Docker Compose environment
- SQLite or local PostgreSQL
- Real-time file synchronization
- Debug mode enabled

### Staging
- AWS ECS Fargate (2 tasks)
- RDS PostgreSQL (t3.micro)
- ElastiCache Redis (t3.micro)
- CloudWatch monitoring enabled
- Manual deployment gate

### Production
- AWS ECS Fargate (3+ tasks)
- RDS PostgreSQL (t3.small+) Multi-AZ
- ElastiCache Redis (cache.t3.small+) Multi-AZ
- Blue-green deployment strategy
- Auto-scaling policies
- Comprehensive monitoring and alerting

## Scalability Features

- **Horizontal Scaling**: Add more ECS tasks
- **Database Scaling**: RDS read replicas, connection pooling
- **Cache Scaling**: ElastiCache cluster mode
- **Load Balancing**: ALB distributes traffic
- **Auto-recovery**: ECS task health checks and restarts

## Security Features

- **VPC Isolation**: Private subnets for databases and cache
- **Security Groups**: Network access control
- **IAM Roles**: Least privilege access
- **Secrets Manager**: Secure credential storage (future)
- **HTTPS**: TLS/SSL for production (future)
- **Input Validation**: Flask request validation
- **CORS**: Configured cross-origin policies
