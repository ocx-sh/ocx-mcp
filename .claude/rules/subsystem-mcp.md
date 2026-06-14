---
paths:
  - src/**
  - tests/**
---

# MCP Subsystem

Standalone crate (`ocx_mcp`, binary `ocx-mcp`) — a Model Context Protocol (MCP)
server that exposes OCX registry/package operations to MCP clients.

> **Status: scaffold.** The server is **not implemented yet**. `src/main.rs` is a
> minimal clap binary (`--version`) that keeps the build/release/smoke pipeline
> green. This rule is a *starting skeleton*, not a spec — it records the intended
> shape so design work has an anchor. Update it as the server takes form; treat
> every "planned" item below as open for an ADR.

Design-pattern catalog + Rust conventions live in `quality-rust.md` (Design
Patterns) + `quality-core.md` (SOLID/DRY/KISS/YAGNI); error/exit-code design in
`quality-rust-errors.md` + `quality-rust-exit_codes.md`. MCP-specific layout below.

## Intended SDK

[`rmcp`](https://github.com/modelcontextprotocol/rust-sdk) — the official MCP Rust
SDK. Added to `Cargo.toml` (with `serde`) when the server lands; until then the crate
deliberately carries only `tokio`, `clap`, `anyhow`, `tracing` plus the `ocx_lib`
path dep (see "Dependency model" below).

## Module Map (planned skeleton)

None of this exists yet; it is the target decomposition, one responsibility per module.

| Path (planned) | Purpose |
|------|---------|
| `main.rs` | Binary entrypoint: parse CLI, init tracing, select transport, run the server, propagate a typed exit code. Today: `--version` only. |
| `transport` | MCP transport binding (stdio and/or streamable HTTP/SSE). **Choice TBD** — likely stdio first. |
| `server` | Server lifecycle: capability negotiation, `init → serve → shutdown`. |
| `capabilities/tools` | MCP **tools** the server exposes (registry/package operations via `ocx_lib`). TBD. |
| `capabilities/resources` | MCP **resources** (e.g. registry/catalog reads exposed as resources). TBD. |
| `capabilities/prompts` | MCP **prompts**, if any. TBD. |
| `error` | `McpError` taxonomy + exit-code classification (see "Error model"). |

## Lifecycle (planned)

```
init   → negotiate protocol version + capabilities with the client
serve  → dispatch tools/resources/prompts requests until the transport closes
shutdown → flush, release resources, return a typed exit code
```

Keep request handlers `async` (Tokio). Follow the async anti-patterns in
`quality-rust.md` — no blocking I/O on the runtime, no `MutexGuard` across `.await`.

## Error model (placeholder)

Not yet defined. Intended shape, aligned with the workspace conventions:

- Library-style errors via `thiserror` (`McpError` enum, `#[non_exhaustive]`,
  `#[source]` on wrapping variants, lowercase no-period messages — see
  `quality-rust-errors.md`).
- Binary boundary (`main.rs`) uses `anyhow` context, logs the full chain once with
  `{err:#}`, and maps to a typed `ExitCode` aligned with `sysexits.h`
  (`quality-rust-exit_codes.md`). MCP protocol-level failures are reported to the
  client as JSON-RPC errors, *not* process exits.

Record the concrete variant→exit-code table here once it exists (mirror the table
style used by sibling subsystems).

## Dependency model

Same as `ocx-mirror` (the shared scaffold): the crate vendors ocx as the
`external/ocx` git submodule and consumes `ocx_lib` as a path dependency into it.
`[patch.crates-io]` re-declares ocx's fork patches pointing at the nested submodules
(`external/ocx/external/...`); CI asserts the binding via `cargo tree -i oci-client`.
Bumping `ocx_lib` = bumping the submodule pointer (procedure in `README.md`). Full
rationale in `CLAUDE.md` → "Dependency model".

## Quality Gate

During review-fix loops, run `task rust:verify` — not full `task verify`.
Full `task verify` = final gate before commit (adds license headers, `cargo deny`,
and the acceptance smoke test).
