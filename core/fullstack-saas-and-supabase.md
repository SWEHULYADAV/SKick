# Full-Stack SaaS Architecture & Supabase Engineering

Production patterns synthesized from **mickaelmamani/saas-toolkit**, **supabase/agent-skills**, and **vercel-labs/agent-skills**. Covers Next.js App Router, Supabase PostgreSQL with strict Row-Level Security (RLS), Stripe subscription state machines, and multi-tenant workspace isolation.

---

## 1. Next.js App Router & Server Component Discipline (Vercel Labs)

1. **Server Components by Default:** Keep components as React Server Components (RSC) to minimize client-side JavaScript bundles and eliminate waterfalls.
2. **Strict Client Boundaries (`'use client'`):** Mark only interactive leaves (buttons with onClick, input fields with useState) as client components.
3. **Server Actions for Mutations (`'use server'`):**
   - Execute database mutations directly inside Server Actions.
   - Always validate inputs using Zod before touching the database.
   - Revalidate cached tags immediately: `revalidatePath('/dashboard')`.

---

## 2. Supabase PostgreSQL & Row-Level Security (RLS) Discipline

Never trust client-side filters for security. All data protection must live in PostgreSQL policies:

### A. Mandatory RLS Enablement
Every single table must have RLS explicitly enabled:
```sql
ALTER TABLE workspaces ENABLE ROW LEVEL SECURITY;
ALTER TABLE documents ENABLE ROW LEVEL SECURITY;
```

### B. Declarative Multi-Tenant Isolation Policy
Ensure users can only query rows belonging to their active workspace membership:
```sql
-- Allow members to view documents within their workspace
CREATE POLICY "Workspace members can view documents"
ON documents
FOR SELECT
USING (
  EXISTS (
    SELECT 1 FROM workspace_members
    WHERE workspace_members.workspace_id = documents.workspace_id
    AND workspace_members.user_id = auth.uid()
  )
);
```

### C. Deterministic Migrations
- Place all database schema changes in timestamped SQL files under `supabase/migrations/`.
- Never execute ad-hoc schema modifications in database dashboards without saving the migration script.

---

## 3. Stripe Subscription State Machine (saas-toolkit)

Ensure subscription state transitions remain resilient against out-of-order network deliveries:

```text
checkout.session.completed ──► active
           │
           ├──► customer.subscription.updated ──► active / past_due / trialing
           │
           └──► customer.subscription.deleted ──► canceled
```

### Resilient Webhook Handling Invariants:
1. **Signature Verification:** Always verify the incoming webhook payload with `stripe.webhooks.constructEvent(payload, signature, secret)`.
2. **Idempotency Gate:** Store processed Stripe `event.id` in a `processed_webhooks` table. If `event.id` already exists, return `200 OK` immediately to prevent duplicate credit allocation.
3. **Database as Single Source of Truth:** Sync customer ID, subscription ID, price ID, and current period end timestamp to the `workspaces` table.
