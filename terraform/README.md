# 🌍 Duolingo Clone — Terraform AWS Infrastructure

This directory contains production-ready **Terraform** Infrastructure-as-Code (IaC) to provision the complete cloud infrastructure specified in the Duolingo Clone Project Synopsis:

- **Amazon VPC**: Isolated virtual network with CIDR `10.0.0.0/16`.
- **Public Subnet**: Subnet with CIDR `10.0.1.0/24` with auto-assigned public IP.
- **Internet Gateway (IGW)**: Explicit egress/ingress route table.
- **Security Group**: Strict firewall rules exposing only required ports:
  - `22` — SSH Remote Administration
  - `80` — HTTP (Traefik Ingress)
  - `443` — HTTPS Secure Web Traffic
  - `8080` — Jenkins CI/CD Automation Server
  - `3001` — Grafana Telemetry Dashboard
  - `6443` — k3s Kubernetes API (Internal VPC)
  - `9090` — Prometheus Metrics (Internal VPC)
- **EC2 Compute Node**: Ubuntu 22.04 LTS (`t3.large`), 40GB gp3 SSD, bootstrapped via `userdata.sh` with Docker, k3s, kubectl, Helm, and Jenkins.
- **Elastic IP**: Deterministic public IP for production domains and CI/CD webhooks.

---

## 🚀 Quickstart Guide

### 1. Prerequisites
- [Terraform](https://developer.hashicorp.com/terraform/downloads) (>= 1.5.0)
- [AWS CLI](https://aws.amazon.com/cli/) configured with proper credentials (`aws configure`)

### 2. Configure Variables
Copy the example variables file:
```bash
cp terraform.tfvars.example terraform.tfvars
```
Edit `terraform.tfvars` with your key pair name and preferred AWS region.

### 3. Initialize & Validate
```bash
terraform init
terraform validate
```

### 4. Review Execution Plan
```bash
terraform plan
```

### 5. Provision Infrastructure
```bash
terraform apply
```

Upon completion, Terraform will output:
- `public_ip`: Elastic Public IP of the host
- `duolingo_app_url`: `http://<public_ip>`
- `jenkins_url`: `http://<public_ip>:8080`
- `grafana_url`: `http://<public_ip>:3001`
- `ssh_command`: SSH login command

### 6. Clean Up Resources
To destroy all provisioned AWS resources:
```bash
terraform destroy
```
