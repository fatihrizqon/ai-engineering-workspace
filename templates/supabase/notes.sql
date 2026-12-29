begin;
create table public.notes (
  id uuid primary key default gen_random_uuid(),
  owner_id uuid not null default auth.uid() references auth.users(id),
  body text not null check (char_length(body) between 1 and 4000)
);
create index notes_owner on public.notes(owner_id);
alter table public.notes enable row level security;
revoke all on public.notes from public, anon, authenticated;
grant select, insert on public.notes to authenticated;
create policy read_own on public.notes for select to authenticated
  using (auth.uid() = owner_id);
create policy add_own on public.notes for insert to authenticated
  with check (auth.uid() = owner_id);
commit;
