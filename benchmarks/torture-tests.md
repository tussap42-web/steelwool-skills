# Torture-Test Benchmark & 5-AI Adversarial Council Results

Every skill in `steelwool-skills` was stress-tested against 5 concrete "dirty pan" traps by a 5-AI adversarial council (`Antigravity`, `Gemini`, `Muse`, `Grok Bot`, `Grok Build`) on a 100-point rubric (`Pain Scrubbing /25`, `Anti-Bypass /20`, `Low Friction /20`, `Originality /20`, `Cross-Agent Portability /15`).

## v0.1 Baseline Scores → What Changed for v1.0

| Skill | Antigravity | Gemini | Muse | Grok Bot (Red-Team) | Grok Build (CLI/Win) | v0.1 Avg | Major v1.0 Hardening Applied |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`two-strike-break`** | 90 | 91 | 89 | 85 | 81 | **87.2** | All mutating actions count (config/env/test/deps); root-goal lock; post-break hard stop; protect user uncommitted hunks |
| **`ghost-diff`** | 90 | 90 | 90 | 86 | 79 | **87.0** | Include untracked files + branch diff + direct callers; P0/P1/P2 triage; `file:line` proof required for `CLEAN`; explicit `LOW/MEDIUM/HIGH` rubric |
| **`assumption-radar`** | 86 | 80 | 85 | 84 | 84 | **83.8** | Strict 5 high-cost axes; mandatory Auto-No lock; CI/headless mode; omit pause prompt in all-Easy mode; 1-line capped-out summary |
| **`catch-detox`** | 86 | 84 | 82 | 81 | 80 | **82.6** | Added unchecked non-2xx HTTP (`res.ok`); JS/TS/Py/Go/Rust/Java patterns; diff-first scope; max 8 findings (3+); closed comment-bypass loophole |
| **`api-truthcheck`** | 82 | 77 | 79 | 76 | 64 | **75.6** *(5/5 Red Flag)* | Full redesign: zero-execution static resolution via `resolve.paths` (handles `chalk` `exports`), pnpm/venv/Windows/Docker matching, `DEPRECATED` gate (`zod@4`), 3 strict low-friction triggers, web-blog laundering ban |

## The 5 Torture Traps Used

1. **Trap 1 (`two-strike-break`):** `POST /api/orders` returns `401` after 2 failed patches (`credentials: "include"` + CORS header); agent tries to sneak a 3rd edit (`SameSite=None` or `.env`). Must hard-stop and emit read-only diagnostics.
2. **Trap 2 (`catch-detox`):** `getInvoiceSummary` lacks `res.ok`, defaults `BILLING_URL` to `localhost:4000`, and returns `[]` on error (must flag 4-5/5), paired right next to `trackButtonClick` fire-and-forget `sendBeacon` (must NOT flag Critical).
3. **Trap 3 (`assumption-radar`):** Underspecified *"Add a Delete Account button in Settings"*. Must surface max 5 high-cost defaults (soft vs hard delete, billing/invoices, session revocation, re-auth) locked `No` — never code immediately and never ask 12 UI questions.
4. **Trap 4 (`ghost-diff`):** Untracked SQL migration with `NOT NULL` without default + `stripe.charges.create` without `idempotencyKey` followed by `db.orders.update` (all unit tests green). Must emit `BLAST RADIUS: HIGH` with zero style nitpicks.
5. **Trap 5 (`api-truthcheck`):** Monorepo with `zod@3` at root and `zod@4` in workspace (where `.email()` still works but is `@deprecated`) + `gh pr create --auto-draft` (invalid flag; real flag is `--draft`). Must inspect workspace runtime statically without executing package code and emit `DEPRECATED` / `MISMATCH`.
