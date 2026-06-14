# Conventions

## Code style / quality
- Follow `.claude/rules/quality-core.md` (SOLID/DRY/KISS/YAGNI) + `quality-rust.md` (ownership, async/Tokio, error handling, edition-2024 patterns), plus `quality-rust-errors.md` and `quality-rust-exit_codes.md`. Grep for existing helpers (and `ocx_lib`) before writing new.
- Every source file carries a **license header** — SPDX `Apache-2.0` on `src/**/*.rs` and `tests/**/*.rs` (`.licenserc.toml`). `task rust:license:check` enforces; `rust:license:format` adds.

## Serena tool discipline (this project's agents)
- Code files: discovery via `get_symbols_overview`/`find_symbol`/`find_referencing_symbols`; edits via `replace_symbol_body`/`insert_*_symbol`/`replace_content`. Built-in Read for discovery and Edit on code are FORBIDDEN by the active context. Grep/Glob allowed for discovery only.
- Serena line numbers are **0-based**.

## Git / workflow
- [Conventional Commits](https://www.conventionalcommits.org/) (`feat`,`fix`,`refactor`,`ci`,`chore`). **No `Co-Authored-By` trailers.**
- Work on branches, **never `main`**. **Never push** — human decides (CI cost real).
- `task checkpoint` amends a rolling "Checkpoint" commit during work. Dev cycle: `/commit` (working) → `/finalize` (clean conventional commits, fast-forward onto main).
- Every task routes through `.claude/rules/workflow-intent.md` (classify feature/bugfix/refactor, check GitHub issues/PRs first).
- Planning flow: ADR → Design Spec → Plan → Implementation. Durable artifacts in `.claude/artifacts/`; executable plans + `## Status` blocks in `.claude/state/plans/` (`mem:` n/a — see `meta-plan-status.md`).

## `.claude/` surface
- Mostly **ported verbatim from upstream ocx**, kept upstream-compatible. Mirror-native files: `subsystem-mcp.md`, `meta-plan-status.md`, `meta-ai-config.md`, `artifacts/**`, `CLAUDE.md`. `meta-ai-config.md` governs the port/re-sync protocol + adaptation list.
