# SteelWool Skills (`steelwool-skills`)

**Five zero-dependency `SKILL.md` packages that scrub the five nastiest AI coding agent failure modes in seconds.**

Compatible with **Antigravity**, **Claude Code**, **OpenAI Codex**, **Cursor**, and **VS Code Copilot** (`agentskills.io` standard).

---

## Install (10 Seconds)

```bash
# Install all 5 skills
npx skills add tussap42-web/steelwool-skills

# Or install a single skill
npx skills add tussap42-web/steelwool-skills --skill two-strike-break
```

---

## Why Developers Install This (Real Output: `ghost-diff`)

Unit tests are green. Linter is quiet. You are 5 seconds from merging a checkout PR. `ghost-diff` runs 3 hostile production scenarios — **zero style nitpicks**:

```markdown
### GHOST-DIFF — BLAST RADIUS: HIGH
- Scope Audited: P0: migrations/20261229_add_tier.sql (untracked), src/checkout.ts + caller src/routes/orders.ts:44; 4 test/CSS files skipped.
- 1. Hostile Data / Double-Tap: src/checkout.ts:3 — No idempotencyKey on stripe.charges.create -> 2 concurrent clicks double-charge the card.
- 2. Partial Failure / Timeout: src/checkout.ts:4 — Stripe succeeds, db.orders.update times out -> money captured, order stuck PENDING.
- 3. Deploy / Rollback Safety: migrations/20261229_add_tier.sql:1 — NOT NULL without DEFAULT crashes existing rows and older pods during rolling deploy.
- Must-Fix Before Ship: (1) nullable/DEFAULT migration, (2) idempotencyKey: orderId, (3) webhook/pre-persist reconciliation.
```

---

## The 5 Skills + Numeric Remote (`SW0`–`SW5`)

You don't need to remember skill names — type a 3-character code (`SW1`–`SW5` or `SW0`) anytime:

| Code | Skill | Dirty Pan (What Burns Hours) | When It Fires |
| :---: | :--- | :--- | :--- |
| **`SW1`** | **[`two-strike-break`](./skills/two-strike-break/SKILL.md)** | Agent loops 10 times patching the same bug and breaks working files | After 2 consecutive failed mutating attempts toward the same user goal |
| **`SW2`** | **[`ghost-diff`](./skills/ghost-diff/SKILL.md)** | Green unit tests hide double-charges, half-crashes, or rollback breaks | Pre-commit / pre-merge review of backend, data, auth, payment, or migration diffs |
| **`SW3`** | **[`assumption-radar`](./skills/assumption-radar/SKILL.md)** | Agent silently guesses `DELETE` / auth / billing rules — or asks 15 questions | Underspecified feature touching deletion, auth, money, schema, or external side effects |
| **`SW4`** | **[`catch-detox`](./skills/catch-detox/SKILL.md)** | Logs look clean at 03:00 AM while `catch {}` or unchecked `fetch` returns `[]` | Auditing AI code, error paths, or diffs across JS/TS, Python, Go, Rust, Java |
| **`SW5`** | **[`api-truthcheck`](./skills/api-truthcheck/SKILL.md)** | Agent hallucinates old SDK methods, `@deprecated` APIs, or fake CLI flags | New file imports, fast-moving major versions (Zod v4, Next 15+), non-trivial CLI flags |
| **`SW0`** | *(Full Pre-Ship)* | Final sanity sweep before shipping a feature | Runs **`SW4` (`catch-detox`) + `SW2` (`ghost-diff`)** back-to-back |

---

## Recommended `AGENTS.md` Snippet

Drop this into your repo's `AGENTS.md` / `CLAUDE.md` / `GEMINI.md` (see [`AGENTS.snippet.md`](./AGENTS.snippet.md)) to enable mid-session guardrails and `SW0`–`SW5` shortcuts:

```markdown
- Before writing code for any feature touching deletion, auth, billing, migrations, or external side effects, run `assumption-radar`.
- If a fix or failing check persists after 2 mutating attempts toward the same goal, stop immediately and run `two-strike-break`.
- Shortcuts: `SW1`=two-strike-break, `SW2`=ghost-diff, `SW3`=assumption-radar, `SW4`=catch-detox, `SW5`=api-truthcheck, `SW0`=catch-detox+ghost-diff.
```

---

## Battle-Tested by a 5-AI Adversarial Council

Every skill was red-teamed against 5 concrete failure traps across **Antigravity**, **Gemini**, **Muse**, **Grok Bot (Red-Team)**, and **Grok Build (Windows + Node 24 + 118 npm packages + `skills-ref validate`)**.

- Full torture tests, scores, and every loophole closed for v1.0: [`benchmarks/torture-tests.md`](./benchmarks/torture-tests.md)
- Reference examples: [`ghost-diff/examples/`](./skills/ghost-diff/examples/blast-radius-cards.md) · [`catch-detox/examples/`](./skills/catch-detox/examples/exempt-vs-toxic.md)

## Validate Locally (Zero Dependencies)

```bash
python3 scripts/validate.py
```

## License

[MIT](./LICENSE)
