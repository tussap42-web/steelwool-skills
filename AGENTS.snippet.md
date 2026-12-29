# AGENTS.md — Recommended Trigger Snippet + Numeric Shortcuts (`SW0`–`SW5`)

Drop this block into your repository's `AGENTS.md` (or `CLAUDE.md` / `GEMINI.md`) so agents reliably trigger mid-session skills AND obey 3-character numeric shortcuts:

```markdown
## SteelWool Skills Rules
- Before writing code for any feature touching deletion, auth, billing, migrations, or external side effects, run `assumption-radar`.
- If a fix or failing check persists after 2 mutating attempts toward the same goal, stop immediately and run `two-strike-break`.
- Numeric shortcuts (trigger immediately when the user includes the code):
  - `SW1` -> `two-strike-break`
  - `SW2` -> `ghost-diff`
  - `SW3` -> `assumption-radar`
  - `SW4` -> `catch-detox`
  - `SW5` -> `api-truthcheck`
  - `SW0` -> `catch-detox` + `ghost-diff` (full pre-ship audit)
```
