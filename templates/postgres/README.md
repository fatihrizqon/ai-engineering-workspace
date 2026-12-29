# Service-owned PostgreSQL

Follow the parent setup. Run npm install pg and npm install -D @types/pg. Set DATABASE_URL for a restricted runtime role and use a separate migration role. Use verified TLS for remote connections. Apply orders.sql once to an empty development database with psql -X -v ON_ERROR_STOP=1 -d kit_dev -f orders.sql as migration owner. Grant runtime only required SELECT and INSERT privileges.

Route handler → verified membership → order service → src/server/orders.ts. Share a bounded pool per process, budget connections across replicas and release checked-out clients in finally. Use one client for BEGIN through COMMIT or ROLLBACK. Bind tenant ID from membership, never from submitted JSON.

```ts
const result = await pool.query(
  'select id, amount_idr from orders where tenant_id = $1 and id = $2',
  [membership.tenantId, orderId]
)
```

Return 404 on no match. Race identical checkout keys and compare stored amount before returning a replay. Check tenant isolation and the history index plan before promotion.
