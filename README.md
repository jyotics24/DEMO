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
├── terraform/          # Infrastructure configuration files
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
├── REQUIRED-SOFTWARE/  # Prerequisites and setup docs
├── Dockerfile          # Application container definition
├── Jenkinsfile         # CI/CD pipeline configuration
├── test.py             # Sample Python application
└── README.md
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

**Prerequisites:** AWS CLI configured, Terraform installed, Docker installed, Jenkins running

```bash
# Clone the repository
git clone https://github.com/jyotics24/docker-terraform-cicd.git
cd docker-terraform-cicd

# Initialize Terraform
terraform init

# Preview infrastructure changes
terraform plan

# Provision infrastructure
terraform apply

# Build Docker image locally
docker build -t myapp:latest .

# Run container locally to test
docker run -p 8080:8080 myapp:latest
```

---

## Objective

To implement end-to-end CI/CD automation using Infrastructure as Code and container-based deployment,
reflecting hands-on experience with real-world DevOps tools and production workflows.

---

## Connect

- LinkedIn: [jyotiprakash-khuntia](https://linkedin.com/in/jyotiprakash-khuntia)
- GitHub: [jyotics24](https://github.com/jyotics24)
