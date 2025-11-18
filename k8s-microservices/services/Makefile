REGISTRY=docker.io/youruser
TAG=latest

build: build-user build-order build-frontend

build-user:
    docker build -t $(REGISTRY)/user-service:$(TAG) ./services/user-service

build-order:
    docker build -t $(REGISTRY)/order-service:$(TAG) ./services/order-service

build-frontend:
    docker build -t $(REGISTRY)/frontend:$(TAG) ./services/frontend

push:
    docker push $(REGISTRY)/user-service:$(TAG)
    docker push $(REGISTRY)/order-service:$(TAG)
    docker push $(REGISTRY)/frontend:$(TAG)

deploy:
    kubectl apply -f k8s/namespace.yaml
    kubectl apply -f k8s/base/ -R