# Release v1.0.0

The first assessment release establishes the SaaS DevOps reference implementation.

## Included

- minimal HTTP service with health, readiness, version and metrics endpoints;
- automated unit and live HTTP tests;
- hardened Docker packaging and Compose-based local observability;
- GitHub Actions CI with linting, static security analysis, coverage gate, container build and smoke test;
- Terraform reference architecture for an AWS ECS Fargate service with load balancing, logs, autoscaling and FinOps tags;
- operational, FinOps and GitHub governance runbooks.

## Rollback principle

A production deployment should retain the previous immutable image reference. If post-deployment health or SLO signals deteriorate, traffic should be returned to that known-good version before deeper diagnosis.
