# Quick Start Guide - Real-Time Dashboard

## 🚀 5-Minute Local Setup

### Prerequisites
- Docker & Docker Compose installed
- Git installed
- ~5GB free disk space

### Step 1: Clone Repository
```bash
git clone https://github.com/jyotics24/docker-terraform-cicd.git
cd docker-terraform-cicd
```

### Step 2: Start Services
```bash
docker-compose up -d
```

### Step 3: Access Application
Open your browser:
- **Application Dashboard**: http://localhost:8080
- **PostgreSQL Admin**: http://localhost:5050 (admin@example.com / admin)
- **Redis Admin**: http://localhost:8081

### Step 4: Test Features
```bash
# Create a user
curl -X POST http://localhost:8080/api/users \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com"}'

# Create an event
curl -X POST http://localhost:8080/api/events \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Event",
    "event_type": "system",
    "severity": "info",
    "description": "This is a test event"
  }'

# Get dashboard summary
curl http://localhost:8080/api/dashboard/summary
```

### Step 5: Stop Services
```bash
docker-compose down
```

---

## 📊 What Gets Started?

| Service | URL | Credentials |
|---------|-----|-------------|
| Flask App | http://localhost:8080 | - |
| PostgreSQL | localhost:5432 | postgres/postgres |
| Redis | localhost:6379 | - |
| pgAdmin | http://localhost:5050 | admin@example.com/admin |
| Redis Commander | http://localhost:8081 | - |

---

## 📝 Example Workflows

### Create and Watch Events in Real-Time
1. Open dashboard at http://localhost:8080
2. Fill out "Create New Event" form
3. Click "Create Event"
4. Watch the event appear in real-time on the dashboard
5. Open another browser tab with the same URL
6. Events created in one tab appear instantly in the other tab

### View Database with pgAdmin
1. Open http://localhost:5050
2. Login: admin@example.com / admin
3. Add new server: hostname=postgres, port=5432, user=postgres, password=postgres
4. Browse tables and data in real-time

### Monitor Redis with Redis Commander
1. Open http://localhost:8081
2. View all Redis keys and values
3. Monitor real-time pub/sub messages

---

## 🐛 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Port 8080 already in use | Kill process: `lsof -ti:8080 \| xargs kill -9` |
| Docker Compose permission denied | Add user to docker group: `sudo usermod -aG docker $USER` |
| Database connection error | Wait 30 seconds for database to start: `docker-compose logs postgres` |
| Frontend shows "Disconnected" | Check browser console (F12) for WebSocket errors |

---

## 📚 Next Steps

- **Read Full Documentation**: See `README.md`, `ARCHITECTURE.md`, `API.md`, `DEPLOYMENT.md`
- **Run Tests**: `docker-compose exec app pytest tests/ -v`
- **Deploy to AWS**: Follow `DEPLOYMENT.md` AWS section
- **Setup Jenkins**: Configure CI/CD with `Jenkinsfile`

---

## 💡 Pro Tips

- **View Logs**: `docker-compose logs -f <service-name>`
- **Execute Commands**: `docker-compose exec app python <command>`
- **Fresh Database**: `docker-compose down -v` (removes volumes)
- **Rebuild Image**: `docker-compose build --no-cache`
- **Access Python Shell**: `docker-compose exec app python` then `from app import db; from app.models import *`

---

## 🆘 Need Help?

1. Check logs: `docker-compose logs`
2. Check services health: `docker-compose ps`
3. Check network: `docker network ls`
4. Reset everything: `docker-compose down -v && docker-compose up -d`
