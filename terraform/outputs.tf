output "vpc_id" {
  description = "The ID of the Duolingo VPC"
  value       = aws_vpc.duolingo_vpc.id
}

output "public_subnet_id" {
  description = "The ID of the public subnet"
  value       = aws_subnet.public_subnet.id
}

output "security_group_id" {
  description = "The ID of the security group"
  value       = aws_security_group.duolingo_sg.id
}

output "instance_ids" {
  description = "The IDs of the EC2 compute instances"
  value       = aws_instance.k3s_compute_node[*].id
}

output "public_ips" {
  description = "The Elastic Public IPs of the compute hosts"
  value       = aws_eip.duolingo_eip[*].public_ip
}

output "duolingo_app_urls" {
  description = "Public URLs for Duolingo Next.js Web App"
  value       = [for ip in aws_eip.duolingo_eip[*].public_ip : "http://${ip}"]
}

output "jenkins_urls" {
  description = "Public URLs for Jenkins CI/CD Automation Web UI"
  value       = [for ip in aws_eip.duolingo_eip[*].public_ip : "http://${ip}:8080"]
}

output "grafana_urls" {
  description = "Public URLs for Grafana Telemetry Dashboards"
  value       = [for ip in aws_eip.duolingo_eip[*].public_ip : "http://${ip}:3001"]
}

output "ssh_commands" {
  description = "Commands to SSH into the compute nodes"
  value       = [for ip in aws_eip.duolingo_eip[*].public_ip : "ssh -i <your-key.pem> ubuntu@${ip}"]
}
