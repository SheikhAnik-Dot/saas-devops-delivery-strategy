# Infrastructure as Code

This directory demonstrates a reproducible AWS container platform for the assessment scenario. It is intentionally not applied by the repository because the assessment does not require a paid live cloud deployment.

The configuration defines:

- a VPC and two availability-zone subnets;
- an Application Load Balancer and health checks;
- an ECS Fargate service with at least two tasks;
- CloudWatch log aggregation and ECS Container Insights;
- service autoscaling between two and six tasks;
- cost-allocation and ownership tags through the provider `default_tags` block.

For a real production environment, HTTPS, private application subnets, a NAT or VPC endpoint strategy, remote encrypted Terraform state, state locking, a dedicated task role, secret injection, WAF controls and an immutable image digest would be added before deployment.

## Safe workflow

```text
terraform fmt -check
terraform init
terraform validate
terraform plan
```

Only an approved plan should progress to `terraform apply`, ideally from a protected deployment workflow rather than a developer laptop.
