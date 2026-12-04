<#
.SYNOPSIS
  Deploys the Duolingo Clone manifests and observability stack to Kubernetes (k3s).
#>

Write-Host "☸️ Deploying Duolingo Clone to Kubernetes (k3s)..." -ForegroundColor Green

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

Write-Host "`nVerifying rollout status..." -ForegroundColor Cyan
kubectl rollout status deployment/backend-deployment -n duolingo-app --timeout=120s
kubectl rollout status deployment/frontend-deployment -n duolingo-app --timeout=120s

Write-Host "`nActive Pods in duolingo-app:" -ForegroundColor Yellow
kubectl get pods -n duolingo-app -o wide
