#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
work=$(mktemp -d /private/tmp/engineering.XXXXXXXX 2>/dev/null || mktemp -d)
export PGHOST="$work" PGDATABASE=postgres PGUSER=kit
initdb -D "$work/db" -U kit --auth-local=trust --auth-host=reject >/dev/null
pg_ctl -D "$work/db" -l "$work/log" -o "-k $work -h ''" -w start
trap 'pg_ctl -D "$work/db" -m fast -w stop' EXIT
psql -X -v ON_ERROR_STOP=1 <<'SQL'
create role authenticated;
create role anon;
create schema auth;
create table auth.users(id uuid primary key);
insert into auth.users values (gen_random_uuid()), (gen_random_uuid());
create function auth.uid() returns uuid language sql as
$$ select current_setting('kit.uid')::uuid $$;
grant usage on schema auth to authenticated;
\i templates/supabase/notes.sql
\i templates/postgres/orders.sql
select min(id::text) as owner, max(id::text) as stranger from auth.users \gset
insert into orders(tenant_id,checkout_key,amount_idr) values (:'owner', :'owner',100);
do $$
begin
  begin
    insert into orders select * from orders;
    raise exception 'duplicate accepted';
  exception when unique_violation then null;
  end;
  if has_table_privilege('anon','public.notes','select') then raise exception 'anonymous read'; end if;
end $$;
set role authenticated;
set kit.uid = :'owner';
insert into notes(body) values ('sample');
select 1 / count(*) from notes;
set kit.uid = :'stranger';
do $$
begin
  if exists(select from notes) then raise exception 'foreign read'; end if;
  begin
    insert into notes(owner_id,body) values(gen_random_uuid(),'forged');
    raise exception 'foreign insert';
  exception when insufficient_privilege then null;
  end;
end $$;
SQL
