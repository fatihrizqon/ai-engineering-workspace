begin;
create table orders (
  tenant_id uuid not null,
  id uuid not null default gen_random_uuid(),
  checkout_key uuid not null,
  amount_idr integer not null check (amount_idr > 0),
  created_at timestamptz not null default now(),
  primary key (tenant_id, id),
  unique (tenant_id, checkout_key)
);
create index order_history on orders(tenant_id, created_at desc, id desc);
commit;
