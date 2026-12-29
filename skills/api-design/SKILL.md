---
name: api-design
description: Use to define REST contracts and idempotency.
---

# Api Design

Specify body limits and machine-readable errors. Bind idempotency key to actor, route and payload digest in a unique record.

**Example** — Return 409 when a checkout key is reused for a different amount.

**Validate** — Race duplicate POSTs and assert a single resource and stable result.

[Technical reference](https://www.rfc-editor.org/rfc/rfc9110)
