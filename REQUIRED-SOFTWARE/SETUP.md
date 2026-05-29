# Required Software & Setup Guide

This document outlines all the software and tools required to run the Docker + Terraform CI/CD Pipeline project.

## Prerequisites

### 1. **Git**
- **Purpose**: Version control system for managing code
- **Installation**:
  - **macOS**: `brew install git`
  - **Ubuntu/Debian**: `sudo apt-get install git`
  - **Windows**: Download from [git-scm.com](https://git-scm.com/download/win)
- **Verify**: `git --version`

### 2. **Docker**
- **Purpose**: Container runtime for building and running containerized applications
- **Installation**:
  - **macOS**: Download [Docker Desktop](https://www.docker.com/products/docker-desktop)
  - **Ubuntu/Debian**: 
    ```bash
    sudo apt-get update
    sudo apt-get install docker.io docker-compose
    sudo usermod -aG docker $USER
    newgrp docker
    ```
  - **Windows**: Download [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop)
- **Verify**: `docker --version` and `docker run hello-world`

### 3. **Terraform**
- **Purpose**: Infrastructure as Code (IaC) tool for provisioning AWS resources
- **Installation**:
  - **macOS**: `brew install terraform`
  - **Ubuntu/Debian**: 
    ```bash
    wget https://releases.hashicorp.com/terraform/1.6.6/terraform_1.6.6_linux_amd64.zip
    unzip terraform_1.6.6_linux_amd64.zip
    sudo mv terraform /usr/local/bin/
    ```
  - **Windows**: Download from [terraform.io/downloads](https://www.terraform.io/downloads)
- **Verify**: `terraform --version`

### 4. **AWS CLI**
- **Purpose**: Command-line interface for managing AWS services
- **Installation**:
  - **macOS**: `brew install awscli`
  - **Ubuntu/Debian**: `sudo apt-get install awscli` or use pip: `pip3 install awscliv2`
  - **Windows**: Download [AWS CLI installer](https://aws.amazon.com/cli/)
- **Verify**: `aws --version`
- **Configuration**:
  ```bash
  aws configure
  # Enter your AWS Access Key ID
  # Enter your AWS Secret Access Key
  # Default region: us-east-1
  # Default output format: json
  ```

### 5. **Python 3 & pip**
- **Purpose**: Runtime for the sample Flask application
- **Installation**:
  - **macOS**: `brew install python3`
  - **Ubuntu/Debian**: `sudo apt-get install python3 python3-pip`
  - **Windows**: Download from [python.org](https://www.python.org/downloads/)
- **Verify**: `python3 --version` and `pip3 --version`

### 6. **Jenkins** (Optional - for CI/CD pipeline)
- **Purpose**: Continuous Integration/Continuous Deployment server
- **Installation**:
  - **Docker approach** (recommended):
    ```bash
    docker run -d -p 8080:8080 -p 50000:50000 \
      -v jenkins_home:/var/jenkins_home \
      jenkins/jenkins:lts
    ```
  - **Standalone**: Download from [jenkins.io](https://www.jenkins.io/download/)
- **Verify**: Access Jenkins at `http://localhost:8080`

---

## Quick Setup Summary

```bash
# Clone the repository
git clone https://github.com/jyotics24/docker-terraform-cicd.git
cd docker-terraform-cicd

# Verify all tools are installed
git --version
docker --version
terraform --version
aws --version
python3 --version

# Configure AWS credentials
aws configure

# Initialize Terraform
cd terraform
terraform init

# Go back to root
cd ..

# Build Docker image locally
docker build -t myapp:latest .

# Run the application locally
docker run -p 8080:8080 myapp:latest

# Test the application
curl http://localhost:8080
curl http://localhost:8080/health
curl http://localhost:8080/info
```

---

## AWS Credentials Setup

### For Jenkins Pipeline:
1. Generate AWS Access Key ID and Secret Access Key from AWS Console
2. In Jenkins:
   - Go to **Manage Jenkins** → **Manage Credentials**
   - Click **Global credentials**
   - Click **Add Credentials**
   - Create credentials for `aws-access-key` and `aws-secret-key`

### For Local Development:
```bash
aws configure
# Follow the prompts to enter AWS credentials
```

---

## Docker Hub Setup (for image push)

1. Create account at [hub.docker.com](https://hub.docker.com)
2. Login to Docker:
   ```bash
   docker login
   # Enter username and password
   ```
3. In Jenkins, add Docker Hub credentials with ID: `dockerhub-credentials`

---

## Terraform Backend (Optional - for state management)

For production use, configure remote state storage:

```hcl
terraform {
  backend "s3" {
    bucket         = "your-bucket-name"
    key            = "terraform/state"
    region         = "us-east-1"
    encrypt        = true
    dynamodb_table = "terraform-lock"
  }
}
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Docker permission denied | Run `sudo usermod -aG docker $USER` and logout/login |
| Terraform command not found | Ensure `/usr/local/bin` is in PATH: `echo $PATH` |
| AWS credentials not working | Run `aws configure` to re-enter credentials |
| Port 8080 already in use | Change port: `docker run -p 9090:8080 myapp:latest` |

---

## References

- [Git Documentation](https://git-scm.com/doc)
- [Docker Documentation](https://docs.docker.com/)
- [Terraform Documentation](https://www.terraform.io/docs)
- [AWS CLI Documentation](https://docs.aws.amazon.com/cli/)
- [Jenkins Documentation](https://www.jenkins.io/doc/)
- [Python Documentation](https://docs.python.org/)
