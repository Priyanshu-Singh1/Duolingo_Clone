variable "aws_region" {
  description = "AWS deployment region"
  type        = string
  default     = "ap-south-1"
}

variable "environment" {
  description = "Deployment environment name (e.g., prod, staging, dev)"
  type        = string
  default     = "duolingo-prod"
}

variable "vpc_cidr" {
  description = "CIDR block for the Duolingo Virtual Private Cloud (VPC)"
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnet_cidr" {
  description = "CIDR block for the public subnet hosting the EC2 compute instance"
  type        = string
  default     = "10.0.1.0/24"
}

variable "availability_zone" {
  description = "Availability zone for the public subnet"
  type        = string
  default     = "ap-south-1a"
}

variable "instance_count" {
  description = "Number of EC2 instances to provision"
  type        = number
  default     = 1
}

variable "instance_type" {
  description = "Compute instance type (AWS Free Tier eligible)"
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "Optional AWS EC2 Key Pair name for SSH access (leave empty if using AWS SSM)"
  type        = string
  default     = ""
}

variable "allowed_ssh_cidr" {
  description = "CIDR block permitted to establish SSH connections on port 22"
  type        = string
  default     = "0.0.0.0/0"
}

variable "root_volume_size" {
  description = "Root EBS storage volume size in GiB (AWS Free Tier includes up to 30 GiB)"
  type        = number
  default     = 25
}
