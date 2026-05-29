# Docker + Terraform CI/CD Pipeline

![DevOps](https://img.shields.io/badge/DevOps-CI%2FCD-blue)
![Jenkins](https://img.shields.io/badge/Jenkins-Pipeline-red)
![Docker](https://img.shields.io/badge/Docker-Container-2496ED)
![Terraform](https://img.shields.io/badge/Terraform-IaC-7B42BC)
![AWS](https://img.shields.io/badge/AWS-Cloud-orange)

## Project Overview

This project demonstrates a complete DevOps workflow integrating Infrastructure as Code (Terraform)
with containerization (Docker) and CI/CD automation (Jenkins).

It automates infrastructure provisioning and application deployment using industry best practices.

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         CI/CD PIPELINE ARCHITECTURE                         │
│                    Jenkins  •  Docker  •  AWS ECR  •  AWS ECS               │
└─────────────────────────────────────────────────────────────────────────────┘

  DEVELOPER                SOURCE CONTROL            CI/CD ENGINE
  ──────────               ──────────────            ────────────

  ┌─────────┐   git push   ┌────────────┐   webhook  ┌─────────────────────┐
  │  Local  │ ──────────►  │   GitHub   │ ─────────► │      Jenkins        │
  │  Code   │              │ Repository │            │                     │
  └─────────┘              └────────────┘            │  ┌───────────────┐  │
                                                     │  │  Jenkinsfile  │  │
                                                     │  │  (Pipeline)   │  │
                                                     │  └───────┬───────┘  │
                                                     └──────────┼──────────┘
                                                                │
                           PIPELINE STAGES
              ┌─────────────────────────────────────────────────┤
              │
              ▼
  ┌───────────────────┐
  │   Stage 1         │
  │   CHECKOUT        │  git clone from GitHub
  │   Source Code     │
  └─────────┬─────────┘
            │
            ▼
  ┌───────────────────┐
  │   Stage 2         │
  │   BUILD           │  docker build -t myapp:latest .
  │   Docker Image    │
  └─────────┬─────────┘
            │
            ▼
  ┌───────────────────┐
  │   Stage 3         │
  │   TERRAFORM       │  terraform init && terraform apply
  │   Provision Infra │
  └─────────┬─────────┘
            │
            ▼
  ┌───────────────────┐     ┌──────────────────────────────┐
  │   Stage 4         │     │        AWS ECR               │
  │   PUSH IMAGE  ────┼────►│  Elastic Container Registry  │
  │   to ECR          │     │  123456.dkr.ecr.ap-south-1   │
  └─────────┬─────────┘     │  .amazonaws.com/myapp:latest │
            │               └──────────────┬───────────────┘
            │                              │
            ▼                              │
  ┌───────────────────┐                   │
  │   Stage 5         │◄──────────────────┘
  │   DEPLOY          │
  │   to AWS ECS      │
  └─────────┬─────────┘
            │
            ▼

  AWS INFRASTRUCTURE
  ──────────────────

  ┌─────────────────────────────────────────────────────────────┐
  │                        AWS ECS CLUSTER                       │
  │                                                             │
  │   ┌─────────────────────────────────────────────────────┐  │
  │   │                  ECS SERVICE                         │  │
  │   │                                                     │  │
  │   │   ┌──────────────┐   ┌──────────────┐              │  │
  │   │   │  Task (v2)   │   │  Task (v2)   │  ◄── new     │  │
  │   │   │  myapp:latest│   │  myapp:latest│              │  │
  │   │   └──────────────┘   └──────────────┘              │  │
  │   │                                                     │  │
  │   │   ┌──────────────┐                                  │  │
  │   │   │  Task (v1)   │  ◄── draining (rolling update)  │  │
  │   │   │  myapp:old   │                                  │  │
  │   │   └──────────────┘                                  │  │
  │   └─────────────────────────────────────────────────────┘  │
  │                             │                               │
  │   ┌─────────────────────────▼───────────────────────────┐  │
  │   │              Application Load Balancer (ALB)         │  │
  │   └─────────────────────────────────────────────────────┘  │
  └─────────────────────────────────────────────────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   End Users / Web    │
                    │   Traffic (Port 80)  │
                    └──────────────────────┘
```

---

## Tools & Technologies

| Layer                | Tool / Service           |
|----------------------|--------------------------|
| Source Control       | GitHub                   |
| CI/CD Engine         | Jenkins                  |
| Containerization     | Docker                   |
| Image Registry       | AWS ECR                  |
| Infrastructure (IaC) | Terraform                |
| Orchestration        | AWS ECS                  |
| Load Balancing       | AWS ALB                  |
| OS                   | Linux                    |

---

## Repository Structure

```
docker-terraform-cicd/
├── terraform/                    # Infrastructure configuration files
│   ├── main.tf                  # Terraform main configuration
│   ├── variables.tf             # Input variables
│   ├── outputs.tf               # Output values
│   └── terraform.tfvars.example # Example variables file
├── REQUIRED-SOFTWARE/           # Prerequisites and setup documentation
│   ├── SETUP.md                # Detailed setup instructions
│   └── README.md               # Quick reference
├── Dockerfile                   # Multi-stage Docker image
├── Jenkinsfile                  # Jenkins CI/CD pipeline configuration
├── requirements.txt             # Python dependencies
├── test.py                      # Flask web application
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

---

## Pipeline Workflow

```
git push → GitHub webhook → Jenkins triggered
→ Checkout code → Docker build → Terraform apply
→ Push image to ECR → Deploy to ECS → ALB routes traffic
```

---

## How to Run

**Prerequisites:** See [REQUIRED-SOFTWARE/SETUP.md](./REQUIRED-SOFTWARE/SETUP.md) for complete setup guide.

### 1. Clone the Repository
```bash
git clone https://github.com/jyotics24/docker-terraform-cicd.git
cd docker-terraform-cicd
```

### 2. Configure AWS Credentials
```bash
aws configure
# Enter your AWS Access Key ID and Secret Access Key
```

### 3. Set Up Terraform Variables
```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars and change bucket_name to a globally unique name
```

### 4. Initialize and Deploy Infrastructure
```bash
terraform init
terraform plan    # Preview changes
terraform apply   # Deploy infrastructure
cd ..
```

### 5. Build Docker Image
```bash
docker build -t myapp:latest .
```

### 6. Test Application Locally
```bash
# Run the application
docker run -p 8080:8080 myapp:latest

# In another terminal, test the endpoints:
curl http://localhost:8080              # Home endpoint
curl http://localhost:8080/health       # Health check
curl http://localhost:8080/info         # Application info
```

### 7. Push to Docker Registry (Optional)
```bash
docker tag myapp:latest <your-docker-hub-username>/myapp:latest
docker login
docker push <your-docker-hub-username>/myapp:latest
```

## Application Endpoints

The Flask application provides the following REST API endpoints:

| Endpoint | Method | Description | Response |
|----------|--------|-------------|----------|
| `/` | GET | Home endpoint | App status and hostname |
| `/health` | GET | Health check for load balancer | `{"status": "healthy"}` |
| `/info` | GET | Application metadata | App name, version, container ID |

### Example Requests

```bash
# Home endpoint
curl http://localhost:8080/
# Response: {"status": "success", "message": "...", "hostname": "...", "environment": "..."}

# Health check
curl http://localhost:8080/health
# Response: {"status": "healthy"}

# Application info
curl http://localhost:8080/info
# Response: {"app_name": "Docker-Terraform-CICD-App", "version": "1.0.0", ...}
```

---

To implement end-to-end CI/CD automation using Infrastructure as Code and container-based deployment,
reflecting hands-on experience with real-world DevOps tools and production workflows.

---

## Connect

- LinkedIn: [jyotiprakash-khuntia](https://linkedin.com/in/jyotiprakash-khuntia)
- GitHub: [jyotics24](https://github.com/jyotics24)
