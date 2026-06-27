pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Установка зависимостей') {
            steps {
                sh '''
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }
        stage('Запуск тестов') {
            steps {
                sh '''
                    pytest tests/ -v --alluredir=allure-results --junitxml=test-results.xml
                '''
            }
        }
    }
    post {
        always {
            allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
            junit 'test-results.xml'
        }
    }
}