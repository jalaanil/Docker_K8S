rem helm install my-hello-release ./hello-python-chart
helm uninstall my-hello-release
docker build -t hello-python:v5 .
docker tag hello-python:v5 jalaanil/hello-python:v5
docker push jalaanil/hello-python:v5
