# Email Calendar

Requires test mailbox and calendar consent. Consult [email-integration](../skills/email-integration/SKILL.md), [google-workspace-integration](../skills/google-workspace-integration/SKILL.md).

Commit booking with outbox. Create calendar event then enqueue confirmation. Reconcile partial failure.

Deliver delivery ledger and recovery procedure. Verify that retry sends one confirmation with correct local time. Record evidence or stop at the failing step and report the blocker.
