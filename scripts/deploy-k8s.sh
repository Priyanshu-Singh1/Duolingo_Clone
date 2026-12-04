#!/bin/bash
set -e

echo "☸️ Deploying Duolingo Clone to Kubernetes (k3s)..."

# 1. Namespaces
kubectl apply -f k8s/namespace.yaml

# 2. Config & Secrets
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml

# 3. Storage & Workloads
kubectl apply -f k8s/backend-pvc.yaml
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/backend-service.yaml
kubectl apply -f k8s/frontend-deployment.yaml
kubectl apply -f k8s/frontend-service.yaml
kubectl apply -f k8s/ingress.yaml
kubectl apply -f k8s/hpa.yaml

# 4. Observability Stack
kubectl apply -f k8s/monitoring/

echo ""
echo "Verifying rollout status..."
kubectl rollout status deployment/backend-deployment -n duolingo-app --timeout=120s
kubectl rollout status deployment/frontend-deployment -n duolingo-app --timeout=120s

echo ""
echo "Active Pods in duolingo-app:"
kubectl get pods -n duolingo-app -o wide
