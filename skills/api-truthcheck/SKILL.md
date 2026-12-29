---
name: api-truthcheck
description: "Prevents hallucinated library APIs, deprecated methods, outdated config schemas, and invented CLI flags using zero-execution, runtime-matched local verification. Activate ONLY when: (1) adding a package/import not yet used in the current file, (2) touching a fast-moving major version (e.g. Zod v4, Tailwind v4, Next 15+, React 19, SDK upgrades), or (3) constructing non-trivial CLI flags or framework config keys. Never activate for language built-ins or symbols already verified and working in the same file."
---

# API Truthcheck

Never code from stale training memory when the installed runtime truth is on disk.

## Strict Activation Triggers (Low Friction)

Run this check **only** on these 3 high-risk triggers:
1. Introducing an import/package **not already used** in the target file.
2. Calling APIs on a package with a **major version shift** or fast-moving SDK/framework.
3. Writing a **non-trivial CLI command/flag** or editing a framework/tool **config schema**.

Skip language built-ins (`Array.map`, `os.path.join`, `git status`) and symbols already imported and passing in the same file.

## Runtime-Matched, Zero-Execution Verification Ladder

Always inspect the **exact runtime tree** that executes the code — never assume repo-root `node_modules/` or bare system `python3`:

1. **Node / TypeScript (npm, pnpm, yarn, monorepos):**
   - Locate `<pkg>/package.json` from the **importing file's directory** without executing the package: walk `createRequire(importerPath).resolve.paths('<pkg>')` and read the first existing `<dir>/<pkg>/package.json` (handles packages like `chalk` where `resolve('<pkg>/package.json')` throws `ERR_PACKAGE_PATH_NOT_EXPORTED`; or use `pnpm why <pkg>`).
   - Read the resolved `package.json` (`version`, `exports`, `types`) and inspect the target `.d.ts` / source file directly (note: `rg` skips `node_modules` unless `--no-ignore` is passed). **Never `require('<pkg>')` arbitrary packages** (avoids side effects and ESM crashes).
2. **Python (POSIX & Windows venv, uv, poetry):**
   - Use the project interpreter (`.venv/bin/python`, `.venv\Scripts\python.exe`, `$VIRTUAL_ENV`, or `uv/poetry run python`) rather than bare system `python3`/`python` when a project env exists.
   - Locate installed module files statically (`<py> -c "import importlib.util; print(importlib.util.find_spec('<pkg>'))"`) and read metadata/source directly without running side-effectful package code.
3. **Go / Rust / Java:**
   - Check `go.mod` + `go doc <pkg>.<Symbol>`, `Cargo.toml` + crate source/docs, or build descriptor.
4. **Containerized Runtimes (Docker / Compose):**
   - If the app runs inside a container whose installed versions differ from the host, inspect inside the container (`docker compose exec <svc> ...`) or explicitly mark `UNVERIFIED (host/container mismatch)`.
5. **CLI Tools:**
   - Run `<cli> <subcommand> --help` before using any non-trivial flag. Never guess flags from memory.

## Deprecation Gate (No False VERIFIED)

While reading `.d.ts`, docstrings, or `--help`, explicitly check for `@deprecated`, `DeprecationWarning`, or `Deprecated` notices. A symbol that still compiles while deprecated MUST be reported as **`DEPRECATED`** with its recommended replacement — **never** `VERIFIED`.

## Compact Verification Receipt

```markdown
### API-TRUTHCHECK
- VERIFIED: `<pkg>@<ver>` — `<symbol/flag>` (`<resolved-path:line>` or `<cli> --help`)
- DEPRECATED: `<pkg>@<ver>` — `<symbol>` marked deprecated (`<resolved-path:line>`); use `<replacement>`
- MISMATCH: `<pkg>@<ver>` — `<expected>` absent; actual API is `<verified alternative>`
- UNVERIFIED: `<pkg/cli>` — <not installed locally | container mismatch>; confirm before running
```

## Anti-Bypass Rules

- **No web-blog laundering:** Never mark `VERIFIED` based on memory, blog posts, or search snippets. `VERIFIED` requires direct installed-file (`file:line`), `go doc`, or local `--help` evidence in the current turn.
- **No silent downgrade or unrequested upgrade:** On `MISMATCH` or `DEPRECATED`, adapt to the installed API (or ask the user before upgrading packages).
