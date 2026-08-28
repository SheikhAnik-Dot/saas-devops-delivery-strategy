# Incident Runbook

## Trigger

Open an incident when customer-facing availability or latency breaches the agreed SLO, an alert indicates sustained service degradation, or a deployment creates material errors.

## First 15 minutes

1. Assign an incident commander and communications owner.
2. Confirm impact using health signals, logs, metrics and recent deployment history.
3. If a new deployment is the probable trigger, stop further releases and roll back to the last known-good image/tag.
4. Preserve logs and timestamps needed for diagnosis.
5. Communicate impact, current mitigation and next update time.

## Recovery

- Restore service before pursuing a perfect root-cause diagnosis.
- Use deployment metadata to identify the release, commit and image involved.
- Validate `/health` and `/ready` after rollback or mitigation.
- Continue monitoring until error rate and latency remain inside the SLO window.

## After recovery

Within two working days, hold a blameless review covering timeline, contributing conditions, detection gaps, customer impact and corrective actions. Each action must have an owner and due date. Repeat incidents should result in automation or design changes rather than larger manual checklists.
