# SaaS DevOps Delivery Strategy - Demonstration Repository

This repository supports an assessment scenario in which a growing SaaS start-up must replace manual deployments and hand-configured servers with a repeatable, observable and cost-aware DevOps delivery approach.

The application is intentionally small. The assessment evidence is the delivery workflow, automated tests, containerisation, Infrastructure as Code, observability configuration and documented operating model.

## Current demonstration endpoints

- `GET /` - service information
- `GET /health` - health signal for deployment checks
- `GET /version` - deployable version information
- `GET /ready` - readiness signal for controlled traffic switching
- `GET /metrics` - Prometheus-compatible request counters

## Run locally

```bash
python -m app.server
```

Then open `http://localhost:8080/health`.

## Container workflow

Build and run only the application:

```bash
docker build -t saas-devops-demo:local .
docker run --rm -p 8080:8080 -e APP_VERSION=1.0.0 saas-devops-demo:local
```

Run the application with a local Prometheus scraper:

```bash
docker compose up --build
```

The application uses a non-root user. The Compose service also drops Linux capabilities, prevents privilege escalation and mounts its root filesystem read-only.

## Infrastructure as Code

The `infrastructure/` directory contains a Terraform reference architecture for an AWS ECS Fargate deployment with an Application Load Balancer, central logs, health checks, autoscaling and mandatory ownership/cost tags. The configuration is evidence of the proposed operating model and is not automatically applied to a paid cloud account.
