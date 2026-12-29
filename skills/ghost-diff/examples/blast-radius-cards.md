# Ghost Diff — Reference Examples (HIGH Risk vs Evidence-Backed CLEAN)

## Example 1: HIGH Blast Radius (Green Unit Tests, Production Crash)

Diff contains an untracked migration (`migrations/20261229_add_tier.sql`) adding `ALTER TABLE users ADD COLUMN billing_tier TEXT NOT NULL;` and a payment handler (`src/checkout.ts`) calling `stripe.charges.create(...)` followed by `db.orders.update(...)`.

```markdown
### GHOST-DIFF — BLAST RADIUS: HIGH
- **Scope Audited:** P0: `migrations/20261229_add_tier.sql` (untracked), `src/checkout.ts` + caller `src/routes/orders.ts:44`; 4 test/CSS files skipped.
- **1. Hostile Data / Double-Tap:** `src/checkout.ts:3` — No `idempotencyKey` passed to `stripe.charges.create`, and `src/routes/orders.ts:44` has no deduplication guard. Two concurrent clicks charge the card twice.
- **2. Partial Failure / Timeout:** `src/checkout.ts:4` — If `stripe.charges.create` succeeds and `db.orders.update` times out or throws, money is captured while the order stays `PENDING` with no reconciliation job or webhook fallback.
- **3. Deploy / Rollback Safety:** `migrations/20261229_add_tier.sql:1` — `NOT NULL` without a `DEFAULT` fails immediately on existing rows and breaks older running pods inserting users during rolling deploy.
- **Must-Fix Before Ship:**
  1. `migrations/20261229_add_tier.sql:1` — Add nullable or `DEFAULT 'free'`, backfill, then enforce `NOT NULL` in a follow-up deploy.
  2. `src/checkout.ts:3` — Pass deterministic `idempotencyKey: orderId` and explicit timeout.
  3. `src/checkout.ts:4` — Persist `charge_intent` before capture or reconcile via Stripe webhook.
```

---

## Example 2: LOW Blast Radius (Every CLEAN Verdict Cites Code Proof)

```markdown
### GHOST-DIFF — BLAST RADIUS: LOW
- **Scope Audited:** P0: `migrations/20261230_add_bio.sql`, `src/profile/updateBio.ts` + caller `src/routes/profile.ts:19`; 2 doc/test files skipped.
- **1. Hostile Data / Double-Tap:** `CLEAN (src/profile/updateBio.ts:12-18)` — Zod schema caps `bio` at 280 chars, trims empty input to `null`, and `UPDATE users SET bio = $1 WHERE id = $2` is naturally idempotent.
- **2. Partial Failure / Timeout:** `CLEAN (src/profile/updateBio.ts:21)` — Single Postgres `UPDATE` with 3s statement timeout; no cross-service boundary.
- **3. Deploy / Rollback Safety:** `CLEAN (migrations/20261230_add_bio.sql:1)` — Nullable `TEXT` column; older pods ignore it cleanly on rolling deploy or rollback.
- **Must-Fix Before Ship:** None
```
