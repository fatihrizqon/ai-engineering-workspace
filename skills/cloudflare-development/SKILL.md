---
name: cloudflare-development
description: Use to configure edge routing and cache.
---

# Cloudflare Development

Separate environments and bindings. Bypass shared cache for authenticated traffic. Ensure origin access respects edge controls.

**Example** — Cache hashed static assets and bypass /api/account.

**Validate** — Compare cache headers and bodies across identities on staging.

[Technical reference](https://developers.cloudflare.com/cache/)
