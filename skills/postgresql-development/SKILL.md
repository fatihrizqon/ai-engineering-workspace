---
name: postgresql-development
description: Use to design migrations and tune SQL.
---

# Postgresql Development

Specify constraints first. Match composite index order to equality then range predicates. Compare plans on representative staging data.

**Example** — For tenant history index (tenant_id, created_at DESC, id DESC).

**Validate** — Check pagination ties and inspect EXPLAIN on the filtered query.

[Technical reference](https://www.postgresql.org/docs/current/using-explain.html)
