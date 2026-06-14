# Core

Standalone Rust binary `ocx-mcp` (crate `ocx_mcp`, bin `ocx-mcp`): an MCP (Model Context Protocol) server exposing OCX registry/package operations to AI clients/agents. Built from the same scaffold as `ocx-mirror`; same authors/conventions, vendoring ocx as a submodule and consuming `ocx_lib` as a path dep.

## Status — early scaffold (TBD surfaces marked)
- The MCP server is **not implemented yet**. No tools/resources/prompts wired.
- `src/main.rs` is intended to be a minimal `clap` binary supporting `--version`; `src/`/`Cargo.toml` may not exist yet at this stage of the scaffold.
- Intended SDK: [`rmcp`](https://crates.io/crates/rmcp). **Transport TBD** (stdio/HTTP not yet chosen).

## Authoritative docs (read these, don't duplicate here)
- `CLAUDE.md` (repo root) — layout table, dependency model, registries, workflow entry.
- `.claude/rules/subsystem-mcp.md` — mirror-native architecture rule: module-map skeleton, MCP server framing, conventions. Path-scoped (auto-loads on `src/**`,`tests/**`). This is the canonical place for the source map as the server takes shape — keep it as the single source of truth, not this memory.
- `.claude/rules/` auto-load by path: `quality-core`, `quality-rust`(+`-errors`,`-exit_codes`), `quality-python`, `workflow-{intent,feature,bugfix,refactor,git,swarm}`, `meta-{plan-status,ai-config}`.

## Source map (src/, single crate, manifest at repo root)
Scaffold stage — concrete module layout is TBD. Skeleton intent:
- Entry point `src/main.rs`: minimal `clap` binary (`--version` today; MCP server wiring later).
- MCP server modules (tools/resources/prompts, transport, OCX bridge into `ocx_lib`) land as the server is implemented; record the layout in `mem:` only once stable — until then defer to `.claude/rules/subsystem-mcp.md`.

## Dependency model (summary — read CLAUDE.md "Dependency model" before touching Cargo.toml)
- `ocx_lib = { path = "external/ocx/crates/ocx_lib" }` — **git submodule** `external/ocx`, NOT a published crate. Bumping ocx_lib = bumping the submodule pointer (procedure in README.md).
- `[patch.crates-io]` re-declares ocx's fork patches into the **nested** submodules (`external/ocx/external/rust-oci-client`, `.../docker_credential`). Patches don't travel with path deps; dropping the table silently resolves unpatched crates.io releases.
- Always clone/checkout `--recurse-submodules`.

See also: `mem:tech_stack`, `mem:suggested_commands`, `mem:conventions`, `mem:task_completion`.
