---
name: email-integration
description: Use to send transactional email.
---

# Email Integration

Render escaped fields from an allowlist. Queue after commit. Honor suppression and classify transient delivery errors.

**Example** — Deduplicate welcome mail by signup event ID.

**Validate** — Replay the job and simulate a hard bounce with no further delivery.

[Technical reference](https://resend.com/docs/dashboard/emails/idempotency-keys)
