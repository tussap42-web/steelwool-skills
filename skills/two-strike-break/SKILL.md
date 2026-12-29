---
name: two-strike-break
description: "Circuit breaker for coding agent fix loops. Activate whenever a bug fix, failing test, build error, or runtime failure persists after two consecutive mutating attempts toward the same user goal or root flow. Blocks a third blind change across source, config, env, test, migration, or dependency files and forces a structured root-cause halt with read-only diagnostics. Do not activate on initial implementation or a single normal test-fix cycle."
---

# Two-Strike Break

Stop blind patch spirals before they burn tokens and corrupt working code.

## Core Rule (Hard Gate)

Count consecutive **mutating attempts** toward the **same user goal / root flow**. Every write action counts as a strike: editing source code, config files, `.env`, tests, migrations, or running `npm/pip` install/upgrade commands.

- **Pure compile/lint typo exception:** Fixing an obvious one-line syntax typo caught before runtime does not consume a strike; any behavioral, logic, config, or dependency change does.
- **Strike 1 fails:** Re-read the full error output and the actual execution path before attempting Strike 2.
- **Strike 2 fails:** **STOP MUTATING.** A third mutating action is forbidden until you output the **Break Report** below and run a **zero-edit diagnostic** confirming a new root cause.

## Mandatory Break Report

After Strike 2 fails, output this exact block before making any further write action:

```markdown
### TWO-STRIKE BREAK (2/2 failed)
- **User Goal / Flow:** <what the user is trying to make work>
- **Strike History:**
  1. <Strike 1 edit> -> <exact observed failure>
  2. <Strike 2 edit> -> <exact observed failure>
- **Falsified Assumption:** <what Strikes 1-2 assumed and the exact output that disproved it>
- **Cleanup Needed:** <whether speculative Strike 1/2 edits should be reverted first>
- **Two Competing Hypotheses (from different layers than Strikes 1-2):**
  1. <Hypothesis A — e.g. network/proxy, env/secret, state, or build layer>
  2. <Hypothesis B — independent layer or boundary>
- **Zero-Edit Diagnostics (1-2 read-only checks):** `<exact read-only command(s) or log/config inspections separating A from B>`
```

## Anti-Bypass Rules

- **No symptom-rename reset:** Changing a `401` into a `403` or `500` during the same fix task does **not** reset the counter. When unsure whether a failure is new or mutated, treat it as the **same** strike.
- **No non-source loophole:** Tweaking `.env`, framework config, test assertions, retries/`sleep`, or package versions still counts as a strike.
- **No "pre-existing" excuse:** Never dismiss a failure as "pre-existing" without proving it fails on an untouched baseline commit.
- **Revert only your speculative mess:** Revert only your own speculative Strike 1-2 hunks before applying a newly verified fix — never discard the user's pre-existing uncommitted work in the same file.
- **Escalate concrete blockers:** If read-only diagnostics expose an external constraint (missing credential, environment restriction, ambiguous requirement), stop and ask the user with the exact evidence.

## Exit Gate & Hard Ceiling

Resume mutating actions only when:
1. The Break Report has been output, AND
2. Fresh read-only diagnostic output confirms a specific new root cause (not a guess).

**Hard ceiling:** If the post-break fix also fails, or the read-only diagnostic is inconclusive, **stop completely** and hand the Break Report to the user instead of looping with more Break Reports.
