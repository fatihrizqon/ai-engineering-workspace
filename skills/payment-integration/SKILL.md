---
name: payment-integration
description: Use to process Midtrans or Xendit notifications.
---

# Payment Integration

Load authoritative order totals. Verify provider authentication and status server-side. Lock the order and enforce legal transitions.

**Example** — A pending event after settlement cannot reopen an IDR invoice.

**Validate** — Reject mismatched amount and replay settlement without double credit.

[Technical reference](https://docs.midtrans.com/docs/https-notification-webhooks)
