# 🦉 Duolingo Clone — DevOps Engineering & Cloud Infrastructure Guide

This document details the complete production DevOps implementation for the **Duolingo Clone** full-stack application, translating the architectural specifications outlined in the project synopsis into production-grade infrastructure-as-code, containerization, orchestration, automation, and observability.

---

## 📋 DevOps & Infrastructure Toolchain Overview

| Tool | Category | Architectural Purpose & Implementation |
|---|---|---|
| **Docker** | Containerization | Multi-stage, non-root container packaging for Next.js 14 frontend and FastAPI backend; root `docker-compose.yml` for unified local stacks. |
| **Kubernetes (k3s)** | Orchestration | Automated deployment, horizontal autoscaling (HPA), self-healing, rolling updates, and ClusterIP service discovery. |
| **Jenkins** | CI/CD Automation | Declarative multi-stage pipeline: linting, Pytest, Docker builds, vulnerability scans, registry push, IaC verification, and zero-downtime rolling updates. |
| **AWS CloudFormation** | IaC Provisioning | Declarative AWS infrastructure in `infrastructure/cfn.yaml` provisioning VPC, subnets, IGW, security group, and bootstrapped EC2 instance. |
| **Terraform** | IaC Provisioning | Modular HashiCorp Terraform configuration in `terraform/` managing VPC, subnets, IGW, routes, security groups, IAM roles, and EC2 with `userdata.sh`. |
| **Amazon VPC & EC2** | Compute & Networking | Custom isolated CIDR `10.0.0.0/16` network with public subnet `10.0.1.0/24` and Ubuntu 22.04 LTS `t3.large` compute node running k3s. |
| **Prometheus** | Observability (Metrics) | Scrapes `/metrics` from FastAPI backend and host telemetry from Node Exporter at `:9100`. |
| **Grafana** | Observability (Dashboards) | Visualizes real-time request rates, p95/p99 latency, HTTP status codes, active learners, and node resource metrics on port `:3001`. |

---

## 🏛️ System Multi-Tier Architecture & k3s Cluster Layout

```
+---------------------------------------------------------------------------------------------------------+
|                                      SYSTEM MULTI-TIER ARCHITECTURE                                     |
+---------------------------------------------------------------------------------------------------------+
| CLIENT TIER:       Next.js 14 Responsive UI (App Router) | Web Audio Synth | Web Speech TTS (Spanish)   |
|                                         (HTTPS :443 / HTTP :80)                                         |
| INGRESS ROUTING:   Traefik Ingress Controller (k3s Built-in Reverse Proxy & SSL Termination)            |
|                                | (ClusterIP :3000)                | (ClusterIP :8000)                   |
| COMPUTE PODS:      [Frontend Pod (Node.js SSR)] <-------------> [Backend Pod (FastAPI Async REST)]      |
|                                                                                                         |
| LOGIC & ENGINE:                                    +----------------+----------------+                  |
|                                                    | Adaptive Engine | Auth & Streaks|                  |
|                                                    +----------------+----------------+                  |
|                                                                      |                                  |
| PERSISTENCE TIER:                                  [SQLite Database / WAL Mode / EBS PV]                |
|                                                                      |                                  |
| OBSERVABILITY:     [Node Exporter :9100] ---> [Prometheus Server :9090] ---> [Grafana Dashboards :3001]|
+---------------------------------------------------------------------------------------------------------+
```

---

## 🔄 CI/CD & DevOps Pipeline Workflow

```
+---------------------------------------------------------------------------------------------------------+
|                                         DEVOPS & K8S PIPELINE DIAGRAM                                   |
+---------------------------------------------------------------------------------------------------------+
| [Git Commit] ---> [Jenkins Webhook] ---> [Unit Tests & Lint] ---> [Docker Multi-Stage Build]            |
|                                                                                 |                       |
| [Grafana Dashboard] <--- [Prometheus Scrapes /metrics] <--- [k3s Rolling Update Pods] <---+ (Push ECR)  |
+---------------------------------------------------------------------------------------------------------+
```

1. **Commit & Trigger**: Code pushed to repository triggers the Jenkins pipeline via webhook.
2. **Lint & Quality**: ESLint verifies frontend TypeScript components; Flake8 verifies Python backend syntax.
3. **Automated Testing**: Pytest executes the test suite verifying API endpoints, gamification mechanics, and the adaptive difficulty engine.
4. **Docker Multi-Stage Build**:
   - `frontend/Dockerfile`: Builds lightweight production Next.js standalone container run by non-root user `nextjs`.
   - `backend/Dockerfile`: Builds Python 3.11 slim image with non-root user `appuser` and SQLite WAL persistence.
5. **Security Scanning**: Images scanned for CVE vulnerabilities via Trivy.
6. **Registry Push**: Images pushed to AWS ECR or Docker Hub with build numbers and `latest` tags.
7. **IaC Validation**: CloudFormation and Terraform templates validated.
8. **k3s Deployment**: Jenkins executes `kubectl apply -f k8s/ -n duolingo-app`.
9. **Zero-Downtime Rollout**: Kubernetes performs rolling pod replacement (`maxSurge: 1`, `maxUnavailable: 0`).
10. **Telemetry**: Prometheus automatically scrapes updated endpoints and metrics are rendered in Grafana.

---

## 📦 Directory Structure

```
.
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app with Prometheus /metrics instrumentation
│   │   ├── database.py          # SQLAlchemy SQLite with WAL mode & env var override
│   │   └── ...
│   ├── Dockerfile               # Multi-stage production container
│   ├── .dockerignore
│   ├── entrypoint.sh            # Seeds db if absent and boots uvicorn
│   └── requirements.txt         # Added prometheus-client and pytest
├── frontend/
│   ├── Dockerfile               # Multi-stage Next.js standalone container
│   ├── .dockerignore
│   └── next.config.ts           # Standalone output mode enabled
├── docker-compose.yml           # Unified local multi-container stack
├── Jenkinsfile                  # 9-stage declarative CI/CD pipeline
├── infrastructure/
│   ├── cfn.yaml                 # AWS CloudFormation IaC template
│   └── README.md
├── terraform/                   # HashiCorp Terraform IaC
│   ├── main.tf                  # VPC, subnets, SG, IAM, EC2, Elastic IP
│   ├── variables.tf             # Configurable parameters
│   ├── outputs.tf               # Output URLs and endpoints
│   ├── versions.tf              # Provider version locks
│   ├── userdata.sh              # Ubuntu bootstrap: Docker, k3s, Jenkins
│   ├── terraform.tfvars.example
│   └── README.md
├── k8s/
│   ├── namespace.yaml           # duolingo-app & monitoring namespaces
│   ├── configmap.yaml           # App configuration
│   ├── secret.yaml              # Application secrets
│   ├── backend-pvc.yaml         # PersistentVolumeClaim for SQLite
│   ├── backend-deployment.yaml  # FastAPI deployment with health probes
│   ├── backend-service.yaml     # ClusterIP service (:8000)
│   ├── frontend-deployment.yaml # Next.js deployment with rolling updates
│   ├── frontend-service.yaml    # ClusterIP service (:3000)
│   ├── ingress.yaml             # Traefik ingress routing
│   ├── hpa.yaml                 # Autoscaling policies
│   └── monitoring/
│       ├── prometheus.yaml      # Prometheus deployment & service (:9090)
│       ├── grafana.yaml         # Grafana deployment & service (:3000)
│       └── node-exporter.yaml   # Node Exporter DaemonSet (:9100)
├── monitoring/
│   ├── prometheus/prometheus.yml # Scrape configurations
│   └── grafana/provisioning/    # Auto-provisioned datasources & dashboards
└── scripts/
    ├── run-docker.sh / .ps1     # Quick start local Docker Compose
    └── deploy-k8s.sh / .ps1     # Quick deploy to k3s
```

---

## ⚡ Operational Command Reference

### 1. Local Containerized Stack (Docker Compose)
Run the full application and monitoring stack locally:
```bash
docker compose up --build -d
```
Service URLs:
- **Frontend App**: `http://localhost:3000`
- **FastAPI Backend**: `http://localhost:8000`
- **Swagger Documentation**: `http://localhost:8000/docs`
- **Prometheus Server**: `http://localhost:9091` (mapped to 9091 to prevent collision with Jenkins on 9090)
- **Grafana Dashboard**: `http://localhost:3001` (login: `admin` / `admin`)

### 2. Standalone Docker Builds & Registry
```bash
docker build -t duolingo-frontend:v1.0 ./frontend
docker build -t duolingo-backend:v1.0 ./backend
docker push username/duolingo-backend:v1.0
docker push username/duolingo-frontend:v1.0
```

### 3. CloudFormation Provisioning
Deploy the complete AWS VPC and k3s compute server:
```bash
aws cloudformation deploy \
  --template-file infrastructure/cfn.yaml \
  --stack-name duolingo-stack \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides EnvironmentName=duolingo-prod InstanceType=t3.large
```

### 4. Terraform Provisioning (User Requested)
Provision the identical infrastructure via Terraform:
```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars
terraform init
terraform plan
terraform apply
```

### 5. Kubernetes (k3s) Orchestration
Apply manifests and verify rolling updates:
```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/ -n duolingo-app
kubectl apply -f k8s/monitoring/
kubectl get pods -n duolingo-app -o wide
kubectl rollout status deployment/backend-deployment -n duolingo-app
```

### 6. Observability Access (Prometheus & Grafana)
Forward port to view real-time Grafana dashboards:
```bash
kubectl port-forward svc/grafana-service 3001:3000 -n monitoring
```
Navigate to `http://localhost:3001` and view the auto-provisioned **Duolingo Clone - Operational Telemetry** dashboard.
