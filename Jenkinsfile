pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                url: 'https://github.com/prashantgk119/fullstack-09-06.git'
            }
        }

        stage('Build Backend') {
            steps {
                sh 'docker build -t contact-backend ./backend'
            }
        }

        stage('Build Frontend') {
            steps {
                sh 'docker build -t contact-frontend ./frontend'
            }
        }

        stage('Deploy') {
            steps {
                sh 'docker compose up -d'
            }
        }
    }
}