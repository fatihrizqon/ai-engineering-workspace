---
name: supabase-development
description: Use to configure Supabase RLS and storage.
---

# Supabase Development

Enable RLS before grants. Scope SELECT with USING and inserts with WITH CHECK. Apply equivalent bucket policies.

**Example** — Require auth.uid() = owner_id on private notes.

**Validate** — Test anonymous, owner and second-user requests including ownership transfer.

[Technical reference](https://supabase.com/docs/guides/database/postgres/row-level-security)
