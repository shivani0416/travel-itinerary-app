pipeline {
    agent any

    stages {

        stage('Clone Repo') {
            steps {
                git 'https://github.com/your-username/travel-itinerary-app.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t travel-app .'
            }
        }

        stage('Run Container') {
            steps {
                bat 'docker run -d -p 5000:5000 travel-app'
            }
        }
    }
}