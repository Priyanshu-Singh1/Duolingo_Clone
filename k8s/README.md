# ☸️ Duolingo Clone — Kubernetes (k3s) Orchestration

This directory contains the production Kubernetes manifests for running the Duolingo Clone application, persistence layer, ingress routing, autoscaling, and telemetry stack on **k3s**.

---

## 📂 Manifest Hierarchy

```
k8s/
├── namespace.yaml                  # Namespaces: duolingo-app & monitoring
├── configmap.yaml                  # Application configuration & env vars
├── secret.yaml                     # Secret credentials & JWT tokens
├── backend-pvc.yaml                # Persistent volume claim for SQLite (WAL mode)
├── backend-deployment.yaml         # FastAPI REST API deployment (Recreate / Rolling)
├── backend-service.yaml            # ClusterIP service for backend (port 8000)
├── frontend-deployment.yaml        # Next.js 14 SSR deployment (RollingUpdate, 2 replicas)
├── frontend-service.yaml           # ClusterIP service for frontend (port 3000)
├── ingress.yaml                    # Traefik Ingress routing /api -> backend, / -> frontend
├── hpa.yaml                        # Horizontal Pod Autoscaler (CPU 70%, 2-10 replicas)
└── monitoring/
    ├── prometheus.yaml             # Prometheus Server (port 9090)
    ├── grafana.yaml                # Grafana Dashboards (svc/grafana-service, port 3000)
    └── node-exporter.yaml          # Node Exporter DaemonSet (port 9100)
```

---

## 🚀 Deployment Instructions

### 1. Create Namespaces
```bash
kubectl apply -f k8s/namespace.yaml
```

### 2. Deploy Application & Ingress
```bash
kubectl apply -f k8s/ -n duolingo-app
```

### 3. Deploy Observability Stack (Prometheus & Grafana)
```bash
kubectl apply -f k8s/monitoring/
```

### 4. Verify Pod Health & Status
```bash
kubectl get pods -n duolingo-app -o wide
kubectl rollout status deployment/backend-deployment -n duolingo-app
kubectl rollout status deployment/frontend-deployment -n duolingo-app
```

### 5. Access Grafana Dashboard
As specified in synopsis section 6:
```bash
kubectl port-forward svc/grafana-service 3001:3000 -n monitoring
```
Then navigate to: `http://localhost:3001` (Default credentials: `admin` / `admin`).
