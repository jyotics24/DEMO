# Complete Run & Test Guide

## 🎯 HOW TO RUN & TEST EVERYTHING

---

## PART 1: LOCAL DEVELOPMENT SETUP (RECOMMENDED START HERE)

### Prerequisites
✅ Docker & Docker Compose installed
✅ Git installed
✅ Terminal/Command line access
✅ ~5GB free disk space
✅ Ports available: 8080, 5432, 6379, 5050, 8081

### Step-by-Step Setup

#### 1️⃣ Clone and Navigate
```bash
cd /path/to/project
git clone https://github.com/jyotics24/docker-terraform-cicd.git
cd docker-terraform-cicd
```

#### 2️⃣ Copy Environment File
```bash
cp .env.example .env
# No changes needed for local development, defaults work
```

#### 3️⃣ Start All Services
```bash
docker-compose up -d

# Verify services are running
docker-compose ps

# Expected output:
# NAME                  STATUS
# dashboard_app         Up 2 minutes (healthy)
# dashboard_postgres    Up 2 minutes (healthy)
# dashboard_redis       Up 2 minutes (healthy)
# dashboard_pgadmin     Up 2 minutes
# dashboard_redis_commander  Up 2 minutes
```

#### 4️⃣ Wait for Database Initialization
```bash
# Check app logs for initialization
docker-compose logs app

# Wait for message: "Running on http://0.0.0.0:8080"
# This takes ~20-30 seconds
```

---

## PART 2: TESTING EVERYTHING

### 🧪 Test 1: Health Checks
```bash
# Test 1: Basic health endpoint
curl http://localhost:8080/health
# Expected: {"status": "healthy", "timestamp": "..."}

# Test 2: Readiness (includes database check)
curl http://localhost:8080/ready
# Expected: {"status": "ready", "timestamp": "..."}

# Test 3: Application info
curl http://localhost:8080/
# Expected: {"app_name": "Real-Time Dashboard", "version": "1.0.0", ...}
```

### 🧪 Test 2: API Endpoints
```bash
# Test 1: Get statistics
curl http://localhost:8080/api/stats
# Expected: {"users": 0, "events": 0, "metrics": 0, "timestamp": "..."}

# Test 2: Create a user
curl -X POST http://localhost:8080/api/users \
  -H "Content-Type: application/json" \
  -d '{"username": "john_doe", "email": "john@example.com"}'
# Expected: {"id": "...", "username": "john_doe", "email": "john@example.com", ...}

# Test 3: List users
curl http://localhost:8080/api/users
# Expected: [{"id": "...", "username": "john_doe", ...}]

# Test 4: Create an event
curl -X POST http://localhost:8080/api/events \
  -H "Content-Type: application/json" \
  -d '{
    "title": "System Started",
    "event_type": "system",
    "severity": "info",
    "description": "Application started successfully"
  }'
# Expected: {"id": "...", "title": "System Started", ...}

# Test 5: List events
curl http://localhost:8080/api/events
# Expected: [{"id": "...", "title": "System Started", ...}]

# Test 6: Create a metric
curl -X POST http://localhost:8080/api/metrics \
  -H "Content-Type: application/json" \
  -d '{"metric_name": "cpu_usage", "value": 45.5, "unit": "percent"}'
# Expected: {"id": "...", "metric_name": "cpu_usage", "value": 45.5, ...}

# Test 7: Get metrics
curl http://localhost:8080/api/metrics
# Expected: [{"id": "...", "metric_name": "cpu_usage", ...}]

# Test 8: Dashboard summary
curl http://localhost:8080/api/dashboard/summary
# Expected: {"user_count": 1, "event_count": 1, "metric_count": 1, ...}
```

### 🧪 Test 3: Real-Time WebSocket Features
```bash
# Method 1: Using browser developer tools (Recommended)
# 1. Open http://localhost:8080 in browser
# 2. Open Developer Tools (F12 or Right-click → Inspect)
# 3. Go to Console tab
# 4. Create events using the form on the page
# 5. Watch events appear in real-time
# 6. Open another browser tab with same URL
# 7. Create event in one tab - see it instantly in other tab

# Method 2: Using wscat (WebSocket terminal)
npm install -g wscat
wscat -c http://localhost:8080/socket.io/?transport=websocket
# Then send JSON events
```

### 🧪 Test 4: Web Interface
```
1. Open browser: http://localhost:8080
2. You should see:
   - ✅ "Real-Time Dashboard" header
   - ✅ Status indicator (green = connected)
   - ✅ Cards showing user/event/metric counts (0, 0, 0)
   - ✅ "Live Events" section (empty initially)
   - ✅ "Create New Event" form
   - ✅ Connection status indicator (bottom right)

3. Interact:
   - Fill "Event Title" field: "Test Event"
   - Select "Event Type": "User"
   - Select "Severity": "Warning"
   - Click "Create Event"
   - ✅ Form clears
   - ✅ Event appears in "Live Events" section
   - ✅ Dashboard counts update
```

### 🧪 Test 5: Database Interface (pgAdmin)
```
1. Open browser: http://localhost:5050
2. Login: admin@example.com / admin
3. Add Server:
   - Hostname: postgres
   - Port: 5432
   - Username: postgres
   - Password: postgres
4. Navigate: Servers → postgres → Databases → dashboard_dev → Schemas → public → Tables
5. You should see: users, events, metrics, sessions tables
6. Right-click table → View/Edit Data
   - ✅ Should see data from your API calls
```

### 🧪 Test 6: Redis Interface (Redis Commander)
```
1. Open browser: http://localhost:8081
2. Select "local" Redis instance
3. You should see:
   - ✅ Redis information
   - ✅ Key-value pairs (if any)
   - ✅ Real-time monitoring
```

### 🧪 Test 7: Automated Unit Tests
```bash
# Run all tests
docker-compose exec app pytest tests/ -v

# Expected output:
# tests/test_routes.py::test_health_endpoint PASSED
# tests/test_routes.py::test_create_user PASSED
# tests/test_routes.py::test_list_users PASSED
# tests/test_routes.py::test_create_event PASSED
# tests/test_routes.py::test_list_events PASSED
# tests/test_routes.py::test_create_metric PASSED
# tests/test_routes.py::test_list_metrics PASSED
# tests/test_routes.py::test_dashboard_summary PASSED
# tests/test_models.py::test_create_user PASSED
# tests/test_models.py::test_create_event PASSED
# ... (more tests)
# ================== X passed in Xs ==================

# Run with coverage
docker-compose exec app pytest tests/ --cov=app --cov-report=term-missing

# Run specific test file
docker-compose exec app pytest tests/test_routes.py -v

# Run specific test
docker-compose exec app pytest tests/test_routes.py::test_create_user -v
```

### 🧪 Test 8: Code Quality & Linting
```bash
# Run linting
docker-compose exec app pylint app/ --exit-zero

# Format check
docker-compose exec app black --check app/

# Flake8
docker-compose exec app flake8 app/ --max-line-length=120

# Security scan
docker-compose exec app bandit -r app/ -ll
```

---

## PART 3: TESTING CHECKLIST ✅

Use this checklist to verify everything works:

- [ ] Docker Compose starts without errors: `docker-compose up -d`
- [ ] All services show as healthy: `docker-compose ps`
- [ ] Health endpoint responds: `curl http://localhost:8080/health`
- [ ] Readiness endpoint responds: `curl http://localhost:8080/ready`
- [ ] Can create user via API
- [ ] Can list users via API
- [ ] Can create event via API
- [ ] Can list events via API
- [ ] Can create metric via API
- [ ] Can list metrics via API
- [ ] Dashboard summary endpoint works
- [ ] Web interface loads at http://localhost:8080
- [ ] Web form allows creating events
- [ ] Events appear in real-time on dashboard
- [ ] pgAdmin connects to database
- [ ] Redis Commander shows Redis instance
- [ ] Unit tests pass: `pytest tests/ -v`
- [ ] Code quality checks pass

---

## PART 4: VIEWING LOGS & DEBUGGING

### View Logs
```bash
# All services
docker-compose logs

# Specific service
docker-compose logs app
docker-compose logs postgres
docker-compose logs redis

# Follow logs in real-time
docker-compose logs -f app

# Last 100 lines
docker-compose logs --tail=100 app
```

### Execute Commands in Container
```bash
# Access Python shell
docker-compose exec app python

# Run one-off commands
docker-compose exec app ls -la
docker-compose exec app python --version

# Access database
docker-compose exec postgres psql -U postgres -d dashboard_dev

# Access Redis CLI
docker-compose exec redis redis-cli
```

### Check Service Health
```bash
# Show service status
docker-compose ps

# Inspect service
docker-compose exec app curl http://localhost:8080/health

# Check logs for errors
docker-compose logs app | grep -i error
```

---

## PART 5: CLEANING UP

### Stop Services
```bash
# Stop all services (keep data)
docker-compose down

# Stop and remove volumes (removes database)
docker-compose down -v

# Remove everything (containers, images, volumes)
docker system prune -a --volumes
```

---

## PART 6: AWS DEPLOYMENT (PRODUCTION)

### Prerequisites
- AWS Account
- AWS CLI configured: `aws configure`
- Terraform installed

### Deploy Steps
```bash
# 1. Prepare Terraform
cd terraform
cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars with your values

# 2. Build and push Docker image
aws ecr create-repository --repository-name dashboard
docker build -t dashboard:latest .
# (follow ECR push instructions)

# 3. Deploy infrastructure
terraform init
terraform plan
terraform apply

# 4. Test
ALB_DNS=$(terraform output -raw alb_dns_name)
curl http://${ALB_DNS}/health
```

---

## PART 7: JENKINS CI/CD SETUP

### Configure Jenkins
```
1. Create new Pipeline job
2. Configure GitHub webhook
3. Set pipeline script path: Jenkinsfile
4. Add AWS credentials to Jenkins
5. Add Docker Hub credentials (optional)
```

### Trigger Pipeline
```bash
# Push code to GitHub
git add .
git commit -m "Update application"
git push origin main

# Jenkins automatically:
# 1. Runs linting and tests
# 2. Builds Docker image
# 3. Pushes to ECR
# 4. Deploys to staging
# 5. Runs smoke tests
# 6. Waits for approval
# 7. Deploys to production
```

---

## COMMON ISSUES & SOLUTIONS

### Issue: "Connection refused"
```bash
# Solution: Wait for services to start
sleep 30
docker-compose ps  # Check status
```

### Issue: "Port already in use"
```bash
# Solution: Kill process using port
lsof -ti:8080 | xargs kill -9
```

### Issue: "Database connection error"
```bash
# Solution: Check PostgreSQL
docker-compose logs postgres
docker-compose exec postgres pg_isready
```

### Issue: "WebSocket connection failed"
```bash
# Solution: Check browser console and app logs
docker-compose logs app | grep -i socket
```

### Issue: "Module not found error"
```bash
# Solution: Rebuild container
docker-compose build --no-cache
docker-compose up -d
```

---

## PERFORMANCE TESTING

### Load Testing (using Apache Bench)
```bash
# Install ab
sudo apt-get install apache2-utils

# Run 1000 requests, 10 concurrent
ab -n 1000 -c 10 http://localhost:8080/health
ab -n 1000 -c 10 -p data.json -T application/json http://localhost:8080/api/events
```

### Stress Testing
```bash
# Install wrk
# Run 4 threads, 100 connections, 60 seconds
wrk -t4 -c100 -d60s http://localhost:8080/health
```

---

## DOCUMENTATION FILES

Read these for more information:
- `README.md` - Project overview
- `QUICKSTART.md` - 5-minute setup
- `ARCHITECTURE.md` - System design
- `API.md` - API documentation
- `DEPLOYMENT.md` - Production deployment guide

---

## SUCCESS CRITERIA

✅ Your setup is complete when:
1. All Docker containers are running
2. Health checks pass
3. You can create and list users/events/metrics
4. Web dashboard loads and works in real-time
5. Unit tests pass
6. You can access pgAdmin and Redis Commander
7. Documentation is read and understood

Congratulations! 🎉 You have a production-ready real-time application!
