---
name: catch-detox
description: "Detects and eliminates silent failures, swallowed exceptions, unchecked non-2xx HTTP responses, fake-success fallbacks, and leaked mocks across JS/TS, Python, Go, Rust, and Java. Activate when auditing AI-generated code, debugging issues where logs look clean despite broken behavior, fixing error-prone functions, or reviewing diffs before merge. Do not activate for pure CSS, copy, or documentation edits."
---

# Catch Detox

Find code that lies quietly when things break and turn silent failures into loud, diagnosable signals.

## Scope First (Token Discipline)

Scan **`git diff` / changed files and their directly called helpers first**. Never crawl an entire large repository unless the user explicitly asks for a repo-wide audit.

## The 6 Toxic Patterns

Scan specifically for these silent failure hiders:

1. **Swallowed Exception / Ignored Error:** JS/TS `catch {}` or `.catch(() => {})`; Python `except Exception: pass`; Go `_ = fn()` or ignored `err`; Rust `.ok()` / `.unwrap_or_default()` hiding real I/O failures; Java empty `catch (Exception e) {}`.
2. **Unchecked Non-2xx / Error-Return Lie:** `fetch(...)` without checking `res.ok` (so HTTP `500` falls through to `res.json()` + `data.items ?? []` without ever entering `catch`), or ignoring SDK `{ data, error }` return fields.
3. **Fake-Success Fallback:** Returning `[]`, `{}`, `null`, `false`, `0`, or HTTP `200 OK` on failure when the caller cannot tell "valid empty result" from "dependency crashed".
4. **Blind Default Masking:** `env.KEY || "dev-secret"`, `BILLING_URL || "http://localhost:4000"`, or `user.role || "guest"` silently masking missing production config or corrupt auth state.
5. **Leaked Mock / Stub Fallback:** Production code falling back to sample records, dummy tokens, or in-memory stubs when an API or database fails.
6. **Over-Broad Try Wrapper:** Wrapping 50+ lines or unrelated I/O + pure logic in one `try` block so unexpected bugs are misclassified as harmless expected errors.

## 03:00 AM Blindness Score (1-5)

Rate every finding by live-outage debugging pain:
- **5 (Critical):** Silent data loss, wrong money/auth state, or fake `200 OK` / empty billing list with zero alert.
- **4 (High):** Dependency crash or HTTP 500 disguised as valid empty state (`return []` / `?? []`).
- **3 (Medium):** Error logged without context (`requestId`, operation, entity key) or caller left unaware.
- **1-2 (Low):** Legitimate narrow best-effort path missing a clear reason comment.

## Output Format

Sort findings highest score first. Report **at most 8 findings scored 3+**, and summarize any remaining findings as counts by score:

```markdown
### CATCH-DETOX REPORT (<shown>/<total> findings; <N> low-score omitted)
- **[Score/5] `path/to/file:line`** — `<toxic pattern>`
  - **The Lie:** <what breaks silently at 03:00 AM>
  - **Detox Fix:** <how to fail loudly with context, typed error, or explicit UI/caller error state>
```

## Anti-Bypass & Best-Effort Rules

- **A comment alone NEVER exempts critical paths:** Slapping `// intentionally ignored` on auth, billing, persistence, or core business logic is a bypass, not a valid exemption.
- **Narrow best-effort allowlist:** Swallowing errors is acceptable **only** for narrow, non-critical side effects (UI analytics/beacons, optional cache warmup, resource close/cleanup) with a narrow catch and a brief why-safe comment (structured warning log recommended on server paths; optional for fire-and-forget browser beacons). Do not flag these as Critical.
- **Verify caller contract before throwing:** Before converting a swallowed error into a thrown exception, inspect the immediate caller so errors surface cleanly instead of causing unhandled process crashes.
- **Review vs fix:** When asked to audit/review, report first. When fixing active code, resolve Score 4-5 findings first and verify with a test that simulates the failure path (including HTTP 500 / non-2xx).
