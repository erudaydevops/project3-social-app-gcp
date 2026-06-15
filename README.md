# 🌐 Social App Microservices (Project 3)

## Stack
- Python Flask Microservices (User, Post, Notification, API Gateway)
- HTML / CSS Frontend
- Docker & Kubernetes (GKE)
- Helm Charts
- ArgoCD (GitOps)
- Terraform

## Local Run
```bash
docker-compose up --build
```
Access at `http://localhost`.

## Architecture
```
[Frontend] -> [Nginx] -> [API Gateway]
                               |
        +----------------------+----------------------+
        |                      |                      |
[User Service]          [Post Service]       [Notification Service]
```
