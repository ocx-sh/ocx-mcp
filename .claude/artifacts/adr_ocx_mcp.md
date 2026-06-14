# ADR: ocx-mcp as a standalone MCP-server crate

## Metadata

**Status:** Proposed
**Date:** 2026-06-14
**Deciders:** OCX maintainers
**GitHub Issue:** N/A
**Related Design Spec:** N/A (skeleton: `.claude/rules/subsystem-mcp.md`)
**Stack Alignment:**
- [x] Decision fits existing stack (Rust 2024 + Tokio, see CLAUDE.md) and conventions in `.claude/rules/subsystem-mcp.md`
- [ ] OR deviation justified in Rationale section
**Domain Tags:** mcp | ci | docs
**Supersedes:** N/A
**Superseded By:** N/A

## Context

OCX needs a Model Context Protocol (MCP) server so AI agents/clients can drive
OCX registry/package operations conversationally. Like `ocx-mirror`, this is a
distinct tool — its own binary, its own release cadence — rather than part of the
`ocx` package-manager CLI. We want it as a sibling repo standing on the same proven
scaffold `ocx-mirror` already uses (vendored `external/ocx` submodule + `ocx_lib`
path dep + fork patches, the 6-target CI/release pipeline, OCI publish, mkdocs site,
pytest harness, ported `.claude/` AI-config).

This ADR records the bootstrapping decision only. The server's transport,
capability surface, and error model are deliberately left open (see "planned" items
in `subsystem-mcp.md`) and will get their own ADRs.

## Decision Drivers

- Reuse the battle-tested `ocx-mirror` scaffold instead of standing up a new one.
- Keep MCP concerns out of the `ocx` CLI (separate binary, separate lifecycle).
- Consume OCX's registry/package primitives directly via `ocx_lib`.
- Minimize innovation tokens: boring, known build/release/docs tooling.

## Considered Options

### Option 1: Standalone Rust crate reusing the ocx-mirror scaffold (chosen)

**Description:** New repo `ocx-sh/ocx-mcp`, Rust binary `ocx-mcp`, vendoring ocx as a
submodule and depending on `ocx_lib`; MCP server built on the `rmcp` SDK.

| Pros | Cons |
|------|------|
| Direct, in-process reuse of `ocx_lib` primitives | Carries the submodule/patch-table maintenance burden |
| Identical tooling/process to ocx-mirror — low operational surprise | Couples release cadence to ocx submodule bumps |
| Rust + `rmcp` keeps one language across OCX tools | `rmcp` is younger than the rest of the stack |

### Option 2: Subcommand inside the `ocx` CLI

**Description:** Ship `ocx mcp serve` from the mono-repo.

| Pros | Cons |
|------|------|
| No new repo/scaffold | Bloats the package-manager CLI with server concerns |
| Shared build | Couples MCP release cadence to ocx releases; mixes lifecycles |

### Option 3: Separate-language server (e.g. TypeScript `@modelcontextprotocol/sdk`)

**Description:** Implement the server outside Rust against a more mature MCP SDK.

| Pros | Cons |
|------|------|
| Most mature MCP SDK ecosystem | Loses in-process `ocx_lib` reuse; reimplements OCX logic or shells out |
| Familiar MCP patterns | Adds a second language/toolchain to OCX |

## Decision Outcome

**Chosen Option:** Option 1 — standalone Rust crate on the ocx-mirror scaffold.

**Rationale:** In-process `ocx_lib` reuse is the deciding factor; it avoids
reimplementing or shelling out to OCX. The ocx-mirror scaffold already solves the
hard vendoring/CI/release problems, so bootstrapping cost is low and the process is
identical to a tool the team already operates. `rmcp` being young is an acceptable,
contained risk versus adding a second language.

### Consequences

**Positive:**
- Tooling/process indistinguishable from `ocx-mirror`.
- Server can call OCX registry/package code directly.

**Negative:**
- Inherits submodule + `[patch.crates-io]` maintenance.

**Risks:**
- `rmcp` API churn — mitigate by pinning and isolating it behind the `transport`/`server` modules.
- Transport choice (stdio vs HTTP/SSE) still open — mitigate with a follow-up ADR before implementation.

## Implementation Plan

1. [x] Bootstrap the repo scaffold from `ocx-mirror` (this change) — no MCP impl.
2. [ ] ADR: transport + capability surface.
3. [ ] Add `rmcp` + `serde`; implement `init → serve → shutdown` over the chosen transport.
4. [ ] Expose the first tools/resources backed by `ocx_lib`.

## Validation

- [x] Crate builds (`cargo build --locked`); `ocx-mcp --version` prints `ocx-mcp 0.1.0`.
- [ ] Acceptance tests cover decision-relevant behavior (smoke only today).
- [ ] Security implications reviewed (registry auth surface) — at implementation.
- [x] `task verify` passes on the scaffold.

## Links

- [subsystem-mcp.md](../rules/subsystem-mcp.md) — MCP module-map skeleton
- [Model Context Protocol](https://modelcontextprotocol.io)
- [rmcp — MCP Rust SDK](https://github.com/modelcontextprotocol/rust-sdk)

---

## Changelog

| Date | Author | Change |
|------|--------|--------|
| 2026-06-14 | OCX maintainers | Initial draft (bootstrap decision) |
