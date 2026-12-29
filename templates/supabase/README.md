# Managed identity and storage

Follow the parent setup. Run npm install @supabase/ssr @supabase/supabase-js. Configure NEXT_PUBLIC_SUPABASE_URL and NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY for a disposable project. Configure exact local callback redirects and two synthetic users.

Create request-scoped SSR clients in src/server/supabase.ts using the request cookies and propagate refreshed cookies to the response. Verify identity with auth.getUser() before loading the account page. Keep user management operations scoped to the verified ID. Use the user session for database and storage requests.

Apply notes.sql once through the development SQL editor or place it in a timestamped Supabase migration. Create a private attachments bucket. Restrict storage.objects SELECT and INSERT to authenticated users where bucket_id = 'attachments' and (storage.foldername(name))[1] = auth.uid()::text. Use a separate quarantine bucket for incoming files. Verify owner read, foreign insert denial and logged-out denial for notes and attachments.
