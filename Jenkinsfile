pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        timestamps()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Environment Check') {
            steps {
                sh 'uname -a'
                sh 'git --version'
                sh 'java -version'
            }
        }

        stage('Project Verification') {
            steps {
                sh 'test -f requirements.txt'
                sh 'test -f python/etl_pipeline.py'
                sh 'test -f terraform/main.tf'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully'
        }
        failure {
            echo 'Pipeline failed. Check console logs.'
        }
    }
}
