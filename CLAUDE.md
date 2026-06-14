# CLAUDE.md

Guide Claude Code (claude.ai/code) in this repo.

## What is ocx-mcp

Standalone Rust binary (`ocx-mcp`) — a [Model Context Protocol](https://modelcontextprotocol.io)
server that exposes [OCX](https://github.com/ocx-sh/ocx) registry/package
operations to MCP clients. Sibling of `ocx-mirror`; split from the same scaffold,
same authors, same conventions. **Status: early scaffold — the MCP server is not
implemented yet.** `src/main.rs` is a minimal clap binary (`--version`); the
server entrypoint (`rmcp`) lands later. Architecture rule:
[.claude/rules/subsystem-mcp.md](./.claude/rules/subsystem-mcp.md)
(module-map skeleton, intended SDK, error model placeholder).

## Layout

| Path | Purpose |
|------|---------|
| `src/` | The crate (binary `ocx-mcp`), package manifest at repo root |
| `external/ocx` | **git submodule** — vendored ocx; `ocx_lib` is a path dep into it |
| `test/` | pytest acceptance harness (currently a single `--version` smoke test) |
| `docs/` + `mkdocs.yml` | mkdocs-material site → GitHub Pages |
| `packaging/metadata.json` | OCX package metadata used by publish workflows |
| `CATALOG.md` + `assets/logo.svg` | Registry catalog description — pushed via `ocx package describe` in `oci-publish.yml` (frontmatter = title/description/keywords) |

## Dependency model (read before touching Cargo.toml)

- `ocx_lib = { path = "external/ocx/crates/ocx_lib" }` — NOT a published crate.
  Bumping ocx_lib = bumping the submodule pointer (procedure in README.md). It is
  kept in the graph from day one so the fork patches bind and the MCP server can
  reuse OCX's registry/package primitives once implemented.
- `[patch.crates-io]` re-declares ocx's fork patches pointing into the
  **nested** submodules (`external/ocx/external/...`). Patches do not travel
  with path deps; dropping the table silently resolves unpatched crates.io
  releases. CI asserts the fork source via `cargo tree -i oci-client`.
- Dependency feature lists are copied exactly from ocx's
  `[workspace.dependencies]` — keep in sync on submodule bumps.
- Clone/checkout always `--recurse-submodules`.

## Build & Development

Task runner [`task`](https://taskfile.dev). `task` (fast check),
`task verify` (full gate), `task rust:verify` (Rust-only loop gate),
`task test` (acceptance smoke), `task docs:serve`. Toolchain via direnv +
`ocx direnv export` (`ocx.toml`). Always `cargo fmt` before commit,
`task verify` after implementation.

Single acceptance test:

```sh
cd test && uv run pytest tests/test_smoke.py -v
```

## Registries

| Channel | Target | Trigger |
|---------|--------|---------|
| Dev | `dev.ocx.sh/ocx/mcp:<ver>-dev_<TS>` | manual `Deploy Dev` workflow |
| Release | `ocx.sh/ocx/mcp:<ver>_<TS>` | tag push `vX.Y.Z` |

Install: `ocx --global add ocx.sh/ocx/mcp`.

## Workflow

Commits: [Conventional Commits](https://www.conventionalcommits.org/)
(`feat:`, `fix:`, `refactor:`, `ci:`, `chore:`). No `Co-Authored-By` trailers.
Work on branches, never `main`. **Never push** — human decides.
`task checkpoint` amends a rolling "Checkpoint" commit during work.

Releases: `task release:prepare` → human reviews → commit + tag + push
(see README.md).

Rules in `.claude/rules/` auto-load by path (`quality-rust`, `quality-core`,
`quality-python`, `subsystem-mcp`, `workflow-*`,
`meta-plan-status`, `meta-ai-config`). Design records live in
`.claude/artifacts/` (ADRs and design specs).

## Skills & Workflow

Every task starts with
[workflow-intent.md](./.claude/rules/workflow-intent.md) — classify
(feature/bugfix/refactor), check GitHub for related issues/PRs, route to
`workflow-feature.md` / `workflow-bugfix.md` / `workflow-refactor.md`.

Skills in `.claude/skills/` (ported from ocx): `/architect`,
`/swarm-plan`, `/swarm-execute`, `/swarm-review`, `/commit`, `/finalize`.
Worker agents the swarm skills spawn live in `.claude/agents/`.

Planning flow: ADR → Design Spec → Plan → Implementation. Templates →
`.claude/templates/artifacts/`; durable artifacts → `.claude/artifacts/`;
executable plans + status tracking → `.claude/state/plans/`
([meta-plan-status.md](./.claude/rules/meta-plan-status.md)).

Dev cycle: `/commit` (working phase, rolling Checkpoints) →
`/finalize` (clean conventional commits, fast-forward onto main). Full
model → [workflow-git.md](./.claude/rules/workflow-git.md).

> The ported AI-config surface (skills, agents, most rules) is plain copies
> from `ocx-mirror`/ocx; mcp-native files (`subsystem-mcp.md`,
> `meta-plan-status.md`, `meta-ai-config.md`, `.claude/artifacts/`, `CLAUDE.md`)
> are owned here.
> [meta-ai-config.md](./.claude/rules/meta-ai-config.md) governs the port /
> re-sync protocol and the adaptation list — register any new port in this file
> the same commit it lands. Keep ported edits upstream-compatible.
