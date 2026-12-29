---
name: production-deployment
description: Use to prepare a staged rollout and rollback.
---

# Production Deployment

Pin artifact digest and configuration version. Verify old binaries tolerate new schema. Obtain production approval before promotion.

**Example** — Pause canary if five-minute error rate exceeds agreed budget.

**Validate** — Rehearse rollback on staging and compare health and queue depth.

[Technical reference](https://docs.github.com/en/actions/how-tos/deploy)
