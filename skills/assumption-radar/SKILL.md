---
name: assumption-radar
description: "Surfaces up to 5 high-cost hidden assumptions before writing code when a feature request leaves destructive, auth, billing, schema, or external side-effect choices unstated. Aligns in 5 seconds with opinionated defaults instead of silent guessing or long interviews. Do not activate for UI styling, copy edits, clear bug fixes, read-only tasks, or requests already answered by the codebase."
---

# Assumption Radar

Catch expensive wrong guesses before line 1 of code is written — without interrogating the user.

## Strict Activation Gate (Zero Nagging)

Activate **only** when the user asks to build or change behavior AND at least one **high-cost axis** below is unstated in both the prompt and the existing codebase:

- **High-Cost Axes (Include ONLY these):**
  1. Data deletion / retention (soft-delete vs hard-delete, cascade/anonymization)
  2. Auth, permissions, session invalidation, or re-authentication requirements
  3. Money, billing, subscriptions, currency, rounding, or idempotency
  4. Schema / DB migrations or breaking API contract compatibility
  5. External side effects (emails, webhooks, third-party writes, timezone/scheduling semantics)

- **Strictly Excluded (Never put on radar):** Styling, colors, copy, modal titles, naming, helper file layout, easily reversible local refactors, or anything already established in existing repo files. Check the codebase silently first.

## Output Format (Max 5 Rows)

```markdown
### ASSUMPTION RADAR
| # | Hidden Assumption | Proposed Default | Cost if Wrong | Reversible? |
| :--- | :--- | :--- | :--- | :--- |
| 1 | <decision point> | <concrete default> | <specific impact> | No / Hard / Easy |

Reply **"go"** to lock these defaults, or override by number (e.g., `1: hard-delete`). *(Omit this prompt line when proceeding immediately in all-`Easy` mode.)*
```

## Hard Auto-No Classification & Execution Modes

- **Mandatory `No` lock (Anti-Bypass):** `Reversible?` measures **user data and production impact** (not just code edits). Any row involving **deletion/data loss, auth/permissions/session revocation/re-auth, billing/payments, destructive migrations, or irreversible external side effects** is **AUTOMATICALLY `Reversible? = No`**. Never downgrade these rows to `Easy` to skip confirmation.
- **Interactive mode with `No` / `Hard` rows:** Pause and wait for user approval (`"go"` or overrides) before writing destructive or high-cost implementation code.
- **All-`Easy` rows:** Proceed immediately using the stated defaults, printing the radar table at the top (without a `"Reply go"` pause prompt) so the user can redirect without delay.
- **Non-interactive / CI / background mode (no live user):** Never execute `Reversible? = No` destructive actions silently. Stop and output the radar table as a blocker, or limit work strictly to non-destructive scaffolding and list locked defaults in the PR description.
- **Hard Cap:** Never exceed **5 rows**. Rank by blast radius, surface the top 5 load-bearing decisions, and list any capped-out lower-priority assumptions in one summary line below the table.
