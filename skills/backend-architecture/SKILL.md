---
name: backend-architecture
description: Use to coordinate transactional writes and background jobs.
---

# Backend Architecture

Define a transaction boundary. Persist an outbox record alongside state. Lease jobs with expiry and cap retries.

**Example** — Use order ID plus event version for a fulfillment key.

**Validate** — Crash after delivery and verify replay produces one shipment.

[Technical reference](https://microservices.io/patterns/data/transactional-outbox.html)
