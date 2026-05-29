# Deployment Guide

## Prerequisites
- Docker & Docker Compose installed
- AWS Account with appropriate permissions
- Terraform installed (v1.0+)
- Git configured
- Jenkins server (for CI/CD)

## Local Development Deployment

### 1. Clone and Setup
```bash
git clone https://github.com/jyotics24/docker-terraform-cicd.git
cd docker-terraform-cicd

# Copy environment template
cp .env.example .env

# Edit .env if needed
nano .env
```

### 2. Start Services with Docker Compose
```bash
# Start all services (app, PostgreSQL, Redis, pgAdmin, Redis Commander)
docker-compose up -d

# Verify all services are running
docker-compose ps

# View logs
docker-compose logs -f app
```

### 3. Access the Application
- **Application**: http://localhost:8080
- **pgAdmin** (PostgreSQL UI): http://localhost:5050
  - Email: admin@example.com
  - Password: admin
- **Redis Commander**: http://localhost:8081

### 4. Initialize Database
```bash
# Flask automatically creates tables on startup
# You can verify by checking the database:
docker-compose exec postgres psql -U postgres -d dashboard_dev -c "\dt"
```

### 5. Stop Services
```bash
docker-compose down
```

---

## AWS Deployment

### 1. Prerequisites Setup
```bash
# Configure AWS CLI
aws configure
# Enter: Access Key ID, Secret Access Key, Region (us-east-1), Output (json)

# Verify AWS credentials
aws sts get-caller-identity
```

### 2. Prepare Terraform
```bash
cd terraform

# Copy example variables
cp terraform.tfvars.example terraform.tfvars

# Edit terraform.tfvars with your values
nano terraform.tfvars
```

**terraform.tfvars content:**
```hcl
aws_region       = "us-east-1"
environment      = "development"
project_name     = "dashboard"
vpc_cidr         = "10.0.0.0/16"

# Database
db_name     = "dashboarddb"
db_username = "postgres"
db_password = "your-secure-password-here" # Change this!

# Instance sizing
rds_instance_class = "db.t3.micro"
rds_storage_gb     = 20
redis_node_type    = "cache.t3.micro"
ecs_desired_count  = 2

# Docker image
app_image = "your-account.dkr.ecr.us-east-1.amazonaws.com/dashboard:latest"
```

### 3. Build and Push Docker Image to ECR
```bash
# Create ECR repository
aws ecr create-repository --repository-name dashboard --region us-east-1

# Get login token
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin \
  $(aws sts get-caller-identity --query Account --output text).dkr.ecr.us-east-1.amazonaws.com

# Build image
docker build -t dashboard:latest .

# Tag for ECR
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
docker tag dashboard:latest ${ACCOUNT_ID}.dkr.ecr.us-east-1.amazonaws.com/dashboard:latest

# Push to ECR
docker push ${ACCOUNT_ID}.dkr.ecr.us-east-1.amazonaws.com/dashboard:latest
```

### 4. Deploy Infrastructure with Terraform
```bash
cd terraform

# Initialize Terraform
terraform init

# Plan deployment
terraform plan -out=tfplan

# Apply deployment (takes ~15-20 minutes)
terraform apply tfplan

# Get outputs
terraform output
```

This creates:
- VPC with public and private subnets
- Application Load Balancer
- RDS PostgreSQL database
- ElastiCache Redis cluster
- ECS Fargate cluster with 2 tasks
- CloudWatch logs and monitoring

### 5. Verify Deployment
```bash
# Get the ALB DNS name
ALB_DNS=$(terraform output -raw alb_dns_name)

# Test health endpoint
curl http://${ALB_DNS}/health

# Test API
curl http://${ALB_DNS}/api/stats

# Access application
echo "Application: http://${ALB_DNS}"
```

### 6. Monitor Deployment
```bash
# View ECS service status
aws ecs describe-services \
  --cluster dashboard-cluster \
  --services dashboard-service \
  --region us-east-1

# View CloudWatch logs
aws logs tail /ecs/dashboard --follow

# View CloudWatch metrics
# Go to AWS Console → CloudWatch → Dashboards
```

---

## CI/CD with Jenkins

### 1. Jenkins Configuration

**1.1 Install Plugins**
- Blue Ocean
- Docker Pipeline
- AWS SDK
- Terraform

**1.2 Configure Credentials**
In Jenkins → Manage Credentials:
- Add AWS Access Key: `aws-access-key`
- Add AWS Secret Key: `aws-secret-key`
- Add Docker Hub credentials (if needed)

**1.3 Create Pipeline Job**
```
New Item → Pipeline
→ Pipeline script from SCM
→ Git repository URL
→ Branch: */main
→ Script path: Jenkinsfile
```

### 2. Pipeline Execution
```
1. Developer pushes code to GitHub
2. GitHub webhook triggers Jenkins
3. Jenkins runs pipeline:
   - Checkout code
   - Lint & code quality
   - Run tests
   - Security scan
   - Build Docker image
   - Push to ECR (main branch only)
   - Deploy to staging
   - Smoke tests
   - Request approval
   - Deploy to production
```

### 3. Monitor Pipeline
```
Jenkins Dashboard → Blue Ocean
→ View build stages
→ View logs
→ Re-run failed stages
```

---

## Rollback Strategy

### Docker Rollback
```bash
# Get previous image versions
docker images | grep dashboard

# Stop current service
aws ecs update-service \
  --cluster dashboard-cluster \
  --service dashboard-service \
  --force-new-deployment

# Check status
aws ecs describe-services \
  --cluster dashboard-cluster \
  --services dashboard-service
```

### Terraform Rollback
```bash
# View previous state
terraform state list

# Rollback to previous state
terraform state pull > rollback.backup.json

# Apply previous version
terraform apply -replace="aws_ecs_service.app"
```

---

## Scaling

### Horizontal Scaling (Add more ECS tasks)
```bash
cd terraform

# Increase desired count
terraform apply -var="ecs_desired_count=5"
```

### Vertical Scaling (Larger instances)
```bash
# Update Terraform variables
terraform apply \
  -var="rds_instance_class=db.t3.small" \
  -var="redis_node_type=cache.t3.small"
```

---

## Troubleshooting

### Issue: ALB shows unhealthy targets
```bash
# Check ECS task logs
aws logs tail /ecs/dashboard --follow

# Check container health
docker ps
docker logs <container-id>
```

### Issue: Database connection errors
```bash
# Verify RDS is accessible
aws rds describe-db-instances --db-instance-identifier dashboard-postgres

# Check security group
aws ec2 describe-security-groups --group-ids sg-xxxxx
```

### Issue: Terraform state conflicts
```bash
# Lock/unlock state
terraform force-unlock <lock-id>

# View state
terraform state show
```

---

## Cost Optimization

- Use t3.micro instances for dev/staging
- Enable auto-scaling to reduce idle capacity
- Use Reserved Instances for production
- Enable S3 for database backups (instead of snapshots)
- Monitor CloudWatch for unused resources
