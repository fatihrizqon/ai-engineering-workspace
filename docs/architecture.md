# ADR 001 • A repository of portable engineering practices

Accepted. Discovery found an unborn main branch, no tracked files, Node 25.9, Python 3.13, Docker and psql clients. No application runtime or database is assumed.

Keep one human-editable policy, task-oriented skills, role cards and numbered procedures. Start with policy, select one workflow by outcome, then read only matching skills and integration notes. Roles own decisions and hand off evidence. Clients consume generated entry files and optional native role definitions. This avoids maintaining five policy variants at the expense of regenerating after edits. File references require repository access.

Templates are independent recipes. Compose the AI layer with either persistence model. Browser → Next.js request boundary → domain service → scoped storage or remote adapter. Place slow retryable side effects behind a transactional outbox and a worker. Keep user identity separate from service credentials. Use the same acceptance cases for fake and sandbox adapters.

Add capabilities by adding a skill directory, linking it from a workflow or role and including a regression case. Record decisions under docs with context, alternatives, consequences, verification and rollback. Revisit packaging when projects need independent release cycles.
