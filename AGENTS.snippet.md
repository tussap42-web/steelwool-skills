# AGENTS.md — Recommended Two-Line Trigger Snippet

Drop these two lines into your repository's `AGENTS.md` (or `CLAUDE.md` / `GEMINI.md`) so agents reliably trigger the two skills that matter mid-session (`two-strike-break` and `assumption-radar`):

```markdown
- Before writing code for any feature touching deletion, auth, billing, migrations, or external side effects, run `assumption-radar`.
- If a fix or failing check persists after 2 mutating attempts toward the same goal, stop immediately and run `two-strike-break`.
```
