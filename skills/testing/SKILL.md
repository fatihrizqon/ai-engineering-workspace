---
name: testing
description: Use to add regression coverage or diagnose flaky tests.
---

# Testing

Reproduce with fixed clock and isolated seed. Assert observable effects at the lowest faithful layer. Mock remote boundaries only.

**Example** — Race two reservations for one seat using separate connections.

**Validate** — See the old behavior fail then repeat the fixed test in shuffled order.

[Technical reference](https://playwright.dev/docs/best-practices)
