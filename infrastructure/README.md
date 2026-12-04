# ☁️ Duolingo Clone — AWS CloudFormation Infrastructure

This directory contains the declarative **AWS CloudFormation** template (`cfn.yaml`) for deploying the Duolingo Clone cloud infrastructure as specified in the project synopsis.

---

## 🛠️ Provisioned AWS Resources

| Resource | AWS Type | Purpose |
|---|---|---|
| **DuolingoVPC** | `AWS::EC2::VPC` | Custom isolated virtual network with CIDR `10.0.0.0/16` |
| **DuolingoIGW** | `AWS::EC2::InternetGateway` | Bidirectional internet egress/ingress |
| **PublicSubnet** | `AWS::EC2::Subnet` | Public subnet `10.0.1.0/24` with auto-assigned public IP |
| **SecurityGroup** | `AWS::EC2::SecurityGroup` | Stateful firewall governing ports `22, 80, 443, 8080, 3001` |
| **EC2ComputeNode** | `AWS::EC2::Instance` | Ubuntu 22.04 LTS (`t3.large`), bootstrapped with Docker, k3s, and Jenkins |

---

## 🚀 Deployment Instructions

### 1. Deploy CloudFormation Stack
```bash
aws cloudformation deploy \
  --template-file infrastructure/cfn.yaml \
  --stack-name duolingo-stack \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides EnvironmentName=duolingo-prod InstanceType=t3.large
```

### 2. View Stack Outputs & Service URLs
```bash
aws cloudformation describe-stacks \
  --stack-name duolingo-stack \
  --query "Stacks[0].Outputs" \
  --output table
```

### 3. Delete Stack
```bash
aws cloudformation delete-stack --stack-name duolingo-stack
```
