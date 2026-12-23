pipeline{
  agent any
  Enviornment{
    REGISTER="http://localhost:5000"
    IMAGE_NAME="Student-demo-app"
  }
stages{
  stage('1.CheckOut'){
    steps{
      checkOut scm
    }
  }
  stage('2. run application'){
        steps{
          echo "The application is running"
          bat "python -m py_compile app.py"
        }
  }
  stage('3 BUILD'){
    steps{
      echo 'it startes to build'
      bat 'docker build -t ${REGISTRY}/${IMAGE_NAME}:{BUILD_NUMBER}'
    }
  }
  stage('4 Pulling')
  {
  steps{
    echo 'pulling  the image'
    bat 'docker pull ${REGISTRY}:${IMAGE_NAME}:{BUILD_NUMBER}'
  }
  }
}
  ports{
    success{
      echo 'CI pipeline created sucessfully'
    }
  }
}
 
  
  
  
