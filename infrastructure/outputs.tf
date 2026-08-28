output "load_balancer_url" {
  description = "Demonstration application URL after successful deployment."
  value       = "http://${aws_lb.main.dns_name}"
}

output "ecs_cluster_name" {
  description = "ECS cluster created by Terraform."
  value       = aws_ecs_cluster.main.name
}

output "cloudwatch_log_group" {
  description = "Central log group for application task logs."
  value       = aws_cloudwatch_log_group.app.name
}
