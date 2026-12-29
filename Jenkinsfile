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
                sh 'python3 --version'
                sh 'terraform version'
            }
        }

        stage('Project Verification') {
            steps {
                sh 'test -f requirements.txt'
                sh 'test -f python/etl_pipeline.py'
                sh 'test -f terraform/main.tf'
            }
        }

        stage('Python CI') {
            steps {
                sh '''
                    python3 -m venv .venv-ci
                    . .venv-ci/bin/activate

                    python -m pip install -r requirements.txt
                    python -m compileall python/
                    python -m pytest tests/ -v
                '''
            }
        }

        stage('Terraform CI') {
            steps {
                dir('terraform') {
                    sh '''
                        terraform fmt -check -recursive
                        terraform init -backend=false -input=false
                        terraform validate
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'All CI checks passed successfully'
        }

        failure {
            echo 'CI failed. Investigate console logs.'
        }
    }
}
