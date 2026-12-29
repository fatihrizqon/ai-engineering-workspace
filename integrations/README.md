# Integration recipes

For each service record the owner, scoped secret names, sandbox endpoint, timeout, retry ceiling, retention and disable switch in the project ADR. Validate responses before mapping them to domain types. Log correlation ID, status and duration only. Retry transient failures with jitter and a deadline only when replay is safe. Honor Retry-After. Reconcile ambiguous writes before retrying.

| Boundary | Starting contract | Failure exercise |
|---|---|---|
| OpenAI or Anthropic | [Provider](../templates/ai/provider.ts) maps native text, completed tool requests and usage. Trim oldest optional context first. Allowlist tools and parse arguments against a closed schema. Enforce actor permissions and approval before effects. | Simulate a timeout before first output. Fall back only within budget and equivalent privacy terms, before output or effects. |
| Supabase | [Owner policy](../templates/supabase/notes.sql) plus session-bound clients. Keep elevated keys out of user request paths. | Attempt to set another owner. |
| PostgreSQL | [Bound query](../templates/postgres/README.md) plus versioned migrations. Set statement timeout below request deadline. | Roll back on constraint error. |
| Email | Outbox row (event_id unique, template_version, recipient_ref, next_attempt). Worker resolves recipient after suppression check and sends event_id as provider idempotency key. | Reconcile lost acknowledgement against provider ID. |
| Google Workspace | Calendar events.insert with calendarId from consent, deterministic provider-valid event ID, summary, start and end with dateTime and timeZone. Store event ID and etag. Request Drive file scope only for selected file features. | On creation conflict fetch and compare booking. On revoked consent pause sync. |
| Indonesian checkout | POST /api/payments creates hosted checkout from stored integer IDR total. For Midtrans verify signature per merchant docs and confirm via status API. For Xendit verify the configured product callback credentials and fetch canonical payment. | Verify merchant, order, currency, amount and final status. Deduplicate event and commit ledger plus fulfillment outbox atomically before 2xx. |
| Cloudflare | Staging DNS → proxied origin with strict TLS. Cache rule for /_next/static/* only, bypass private pages, APIs and cookie-bearing responses. Keep staging bindings separate. | Test two accounts and rehearse reverting the rule. |
| GitHub | [Read-only CI](../.github/workflows/workspace.yml). Protect main with required checks. Use a separate approved deployment environment with short-lived credentials. | Fork PRs must pass without secrets. |

For signed callbacks preserve raw bytes, apply the provider's exact verification method and timestamp window when available, reject invalid requests before writes and retain a unique event reference for replay protection. Never assume vendors share a signature format.
