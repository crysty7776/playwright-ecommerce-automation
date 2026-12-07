pipeline {
    agent any

    stages {
        stage('1. Install Dependencies') {
            steps {
                dir('C:\\Users\\cryst\\OneDrive\\Desktop\\Automation haine') {
                    bat 'pip install -r requirements.txt'
                    bat 'python -m playwright install chromium'
                }
            }
        }

        stage('2. Run Automated Tests') {
            steps {
                dir('C:\\Users\\cryst\\OneDrive\\Desktop\\Automation haine') {
                    bat 'python -m pytest --screenshot=only-on-failure --tracing=retain-on-failure --output="%WORKSPACE%\\test-results" --junitxml="%WORKSPACE%\\test-results.xml"'
                }
            }
        }
    }

    post {
        always {
            junit 'test-results.xml'
            archiveArtifacts artifacts: 'test-results/**/*', allowEmptyArchive: true
        }
    }
}