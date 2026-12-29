---
name: authentication-authorization
description: Use to implement login and resource permissions.
---

# Authentication Authorization

Verify session server-side. Resolve active membership and permission on every mutation. Invalidate stale sessions.

**Example** — Scope update by both project ID and authenticated tenant.

**Validate** — Replay after logout and after membership removal and verify zero writes.

[Technical reference](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
