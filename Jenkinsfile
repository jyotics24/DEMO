pipeline {
    agent any

    environment {
        // AWS Credentials
        AWS_ACCESS_KEY_ID     = credentials('aws-access-key')
        AWS_SECRET_ACCESS_KEY = credentials('aws-secret-key')
        AWS_DEFAULT_REGION    = 'us-east-1'

        // Docker Registry
        ECR_REGISTRY          = "${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_DEFAULT_REGION}.amazonaws.com"
        IMAGE_NAME            = "dashboard"
        IMAGE_TAG             = "${env.BUILD_ID}"

        // Application
        FLASK_ENV             = "development"
    }

    options {
        timestamps()
        timeout(time: 1, unit: 'HOURS')
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    stages {
        stage('Checkout') {
            steps {
                echo '🔄 Checking out code...'
                checkout scm
            }
        }

        stage('Lint & Code Quality') {
            steps {
                echo '🔍 Running code quality checks...'
                sh '''
                    python3 -m pip install --upgrade pip
                    python3 -m pip install -r requirements.txt

                    echo "Running Black..."
                    python3 -m black --check app/ tests/ || true

                    echo "Running Flake8..."
                    python3 -m flake8 app/ tests/ --max-line-length=120 || true

                    echo "Running Pylint..."
                    python3 -m pylint app/ --exit-zero || true
                '''
            }
        }

        stage('Unit Tests') {
            steps {
                echo '✅ Running unit tests...'
                sh '''
                    python3 -m pytest tests/ \
                        --verbose \
                        --cov=app \
                        --cov-report=html:htmlcov \
                        --cov-report=xml:coverage.xml \
                        --junitxml=test-results.xml
                '''
            }
            post {
                always {
                    junit 'test-results.xml'
                    publishHTML(target: [
                        reportDir: 'htmlcov',
                        reportFiles: 'index.html',
                        reportName: 'Coverage Report'
                    ])
                }
            }
        }

        stage('Security Scan') {
            steps {
                echo '🔒 Running security scans...'
                sh '''
                    echo "Running Bandit for security vulnerabilities..."
                    python3 -m bandit -r app/ -ll || true

                    echo "Checking dependencies for vulnerabilities..."
                    pip install safety
                    safety check --json > safety-report.json || true
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                echo '🐳 Building Docker image...'
                sh '''
                    docker build \
                        --tag ${IMAGE_NAME}:${IMAGE_TAG} \
                        --tag ${IMAGE_NAME}:latest \
                        .

                    docker images | grep ${IMAGE_NAME}
                '''
            }
        }

        stage('Push to ECR') {
            when {
                branch 'main'
            }
            steps {
                echo '📤 Pushing image to AWS ECR...'
                sh '''
                    aws ecr get-login-password --region ${AWS_DEFAULT_REGION} | \
                        docker login --username AWS --password-stdin ${ECR_REGISTRY}

                    docker tag ${IMAGE_NAME}:${IMAGE_TAG} ${ECR_REGISTRY}/${IMAGE_NAME}:${IMAGE_TAG}
                    docker tag ${IMAGE_NAME}:latest ${ECR_REGISTRY}/${IMAGE_NAME}:latest

                    docker push ${ECR_REGISTRY}/${IMAGE_NAME}:${IMAGE_TAG}
                    docker push ${ECR_REGISTRY}/${IMAGE_NAME}:latest
                '''
            }
        }

        stage('Deploy to Staging') {
            when {
                branch 'main'
            }
            steps {
                echo '🚀 Deploying to staging environment...'
                sh '''
                    cd terraform

                    terraform init
                    terraform workspace select staging || terraform workspace new staging

                    terraform plan -var-file="staging.tfvars" -out=tfplan
                    terraform apply -input=false tfplan

                    cd ..
                '''
            }
        }

        stage('Smoke Tests') {
            when {
                branch 'main'
            }
            steps {
                echo '🧪 Running smoke tests on staging...'
                sh '''
                    sleep 30

                    ALB_DNS=$(cd terraform && terraform output -raw alb_dns_name)

                    echo "Testing health endpoint..."
                    curl -f http://${ALB_DNS}/health || exit 1

                    echo "Testing readiness endpoint..."
                    curl -f http://${ALB_DNS}/ready || exit 1

                    echo "Testing API endpoints..."
                    curl -f http://${ALB_DNS}/api/stats || exit 1
                '''
            }
        }

        stage('Approval for Production') {
            when {
                branch 'main'
            }
            steps {
                input 'Approve deployment to production?'
            }
        }

        stage('Deploy to Production') {
            when {
                branch 'main'
            }
            steps {
                echo '🌍 Deploying to production environment...'
                sh '''
                    cd terraform

                    terraform workspace select production || terraform workspace new production

                    terraform plan -var-file="production.tfvars" -out=tfplan
                    terraform apply -input=false tfplan

                    cd ..
                '''
            }
        }
    }

    post {
        success {
            echo '✅ Pipeline completed successfully!'
            // Send success notification
        }
        failure {
            echo '❌ Pipeline failed. Check logs above.'
            // Send failure notification
        }
        always {
            cleanWs()
        }
    }
}
