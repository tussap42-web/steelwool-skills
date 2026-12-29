---
name: ghost-diff
description: "Adversarial production-failure review for backend, data, auth, payment, migration, or state-changing diffs before commit, merge, or deploy. Simulates three hostile real-world scenarios (bad/duplicate data, partial failure/timeout, and deploy/rollback incompatibility) and outputs an evidence-backed Blast Radius Card. Do not activate for pure CSS/styling, copy, documentation, or test-only changes."
---

# Ghost Diff

Unit tests pass in clean rooms. Production breaks in dirty ones. Stress-test the diff against real-world chaos before it ships.

## Deterministic Scope & Large-PR Triage

Inspect the full change surface: `<base>...HEAD` branch diff (when committed), uncommitted/staged changes, **and untracked new files** (`git status --short`, critical so new migrations are never missed) — or changed files directly when `git` is unavailable. Inspect both directly called helpers **and immediate callers/routes**. **Skip** lockfiles, generated artifacts, pure CSS, docs, and tests, and report how many files were skipped.

On large diffs (10+ files), triage strictly in priority order and **do not close the card until P0 and P1 are fully audited**:
- **P0 (Highest):** `migrations`, `schema`, `auth`, `session`, `payment`, `billing`, `checkout`, `stripe`, `webhook`
- **P1 (Next):** HTTP/RPC handlers, queue workers, file uploads, DB writes, cache invalidation
- **P2 (Cap at 10 files):** Remaining runtime logic (state explicitly if truncated).

## The 3 Hostile Scenarios

Run every prioritized path through all three lenses:

1. **Hostile Data & Concurrency:**
   - What happens on `0` rows, `null`/missing fields, huge inputs, timezone/encoding edge cases, or **double-click / duplicate webhook retry**?
   - Are writes idempotent under concurrent retries?
2. **Partial Failure (Half-Crash):**
   - When a flow crosses two boundaries (e.g., Payment API + DB write, Upload + DB record, External HTTP + Queue), what happens if Step 1 succeeds and Step 2 times out or fails?
   - Do outbound network calls enforce explicit timeouts?
3. **Deploy & Rollback Compatibility:**
   - During rolling deploy or a rollback 10 minutes later, do schema changes (`NOT NULL` without default, dropped/renamed columns), cache key formats, or API payload changes break old or new instances?

## Severity Rubric & Output Format (Blast Radius Card)

- **HIGH:** Confirmed data corruption, double-charge, auth bypass, or guaranteed deploy/rollback crash.
- **MEDIUM:** Missing timeout, partial state risk on transient failure, or edge-case crash under rare inputs.
- **LOW:** All 3 scenarios verified `CLEAN` with `file:line` guards.

```markdown
### GHOST-DIFF — BLAST RADIUS: <LOW | MEDIUM | HIGH>
- **Scope Audited:** <P0/P1/P2 files inspected; skipped/capped counts>
- **1. Hostile Data / Double-Tap:** <`file:line` concrete failure path, OR `CLEAN (`file:line`) — <verified guard>`>
- **2. Partial Failure / Timeout:** <`file:line` concrete failure path, OR `CLEAN (`file:line`) — <verified guard>`>
- **3. Deploy / Rollback Safety:** <`file:line` concrete failure path, OR `CLEAN (`file:line`) — <verified guard>`>
- **Must-Fix Before Ship:** <concrete items with `file:line` (list all HIGH items, plus top 3 MEDIUM); `None` if clean>
```

## Anti-Bypass Rules

- **Evidence required for BOTH Risk and CLEAN:** Every reported risk AND every `CLEAN` verdict MUST cite an exact `file:line` and either the concrete failure sequence or the specific guard observed in code. Uncited `CLEAN — looks fine` lines are forbidden.
- **No false alarm padding:** Do not invent theoretical risks when code genuinely has guards (e.g., unique constraint + idempotency key).
- **Zero linter overlap:** Style nitpicks, naming opinions, and formatting comments are strictly forbidden.
