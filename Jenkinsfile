pipeline {
    agent any

    environment {
        IMAGE_NAME = "dhruvrp/motiv8"
        K8S_DIR = "k8s"
    }

    stages {
        stage('Checkout Code') {
            steps {
                git branch: 'main',
                    credentialsId: 'github-token',
                    url: 'https://github.com/pateldhruv99/motiv8.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo "Building Docker image..."
                bat "docker build -t ${IMAGE_NAME}:latest ."
            }
        }

        stage('Push Docker Image') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-login', usernameVariable: 'USER', passwordVariable: 'PASS')]) {
                    bat """
                    echo %PASS% | docker login -u %USER% --password-stdin
                    docker push ${IMAGE_NAME}:latest
                    """
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                echo "Deploying to Kubernetes..."
                bat """
                kubectl apply -f ${K8S_DIR}\\motiv8-deployment.yaml
                kubectl apply -f ${K8S_DIR}\\motiv8-service.yaml
                kubectl rollout status deployment/motiv8-deployment
                """
            }
        }
    }

    post {
        success {
            echo '✅ Deployment successful! App live on NodePort 30008.'
        }
        failure {
            echo '❌ Build failed! Check Jenkins logs.'
        }
    }
}
