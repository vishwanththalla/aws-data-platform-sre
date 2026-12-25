output "vpc_id" {
  description = "Data platform VPC ID"
  value       = aws_vpc.main.id
}

output "vpc_cidr" {
  description = "Data platform VPC CIDR"
  value       = aws_vpc.main.cidr_block
}
