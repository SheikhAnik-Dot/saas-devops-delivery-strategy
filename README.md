# SaaS DevOps Delivery Strategy - Demonstration Repository

This repository supports an assessment scenario in which a growing SaaS start-up must replace manual deployments and hand-configured servers with a repeatable, observable and cost-aware DevOps delivery approach.

The application is intentionally small. The assessment evidence is the delivery workflow, automated tests, containerisation, Infrastructure as Code, observability configuration and documented operating model.

## Current demonstration endpoints

- `GET /` - service information
- `GET /health` - health signal for deployment checks
- `GET /version` - deployable version information
- `GET /metrics` - Prometheus-compatible request counters

## Run locally

```bash
python -m app.server
```

Then open `http://localhost:8080/health`.
