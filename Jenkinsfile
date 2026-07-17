pipeline {

    agent any

    environment {

        IMAGE_NAME = "chaitu197480/url-shortener"

        IMAGE_TAG = "${BUILD_NUMBER}"

    }

    stages {

        stage('Checkout Source') {

            steps {

                checkout scm

            }

        }

        stage('Install Dependencies') {

            steps {

                bat '''
                python -m pip install --upgrade pip
                pip install -r requirements.txt
                '''

            }

        }

        stage('Run Unit Tests') {

            steps {

                bat '''
                pytest
                '''

            }

        }

        stage('Build Docker Image') {

            steps {

                bat '''
                docker build -t %IMAGE_NAME%:%IMAGE_TAG% .
                '''

            }

        }

        stage('Docker Login') {

            steps {

                withCredentials([usernamePassword(
                        credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS')]) {

                    bat '''
                    echo %DOCKER_PASS% | docker login -u %DOCKER_USER% --password-stdin
                    '''

                }

            }

        }

        stage('Push Docker Image') {

            steps {

                bat '''
                docker push %IMAGE_NAME%:%IMAGE_TAG%
                '''

            }

        }

        stage('Deploy using Helm') {

            steps {

                bat """
                helm upgrade --install url-shortener helm/url-shortener ^
                --set image.repository=%IMAGE_NAME% ^
                --set image.tag=%IMAGE_TAG%
                """

            }

        }

    }

    post {

        success {

            echo "Pipeline completed successfully."

        }

        failure {

            echo "Pipeline failed."

        }

        always {

            cleanWs()

        }

    }

}