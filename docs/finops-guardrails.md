# FinOps Guardrails

The start-up's cloud-cost problem is treated as an engineering feedback problem rather than a finance-only problem.

- Every cloud resource must carry `Application`, `Environment`, `Owner`, `CostCentre` and `ManagedBy` tags.
- Budgets are reviewed by product and engineering owners each month.
- Non-production resources should use schedules or scale-down policies where practical.
- Compute is right-sized from observed utilisation, not peak guesses.
- Autoscaling must have both minimum and maximum bounds.
- New managed services require an explicit cost/operability trade-off in an architecture decision record.
- Unit-cost indicators such as cost per active customer and cost per request are reviewed as the product scales.
