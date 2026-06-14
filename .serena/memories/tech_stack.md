# Tech Stack

- Rust **edition 2024**, toolchain pinned `rust-toolchain.toml` channel **1.95.0** (rustfmt+clippy). Keep in sync with `external/ocx/rust-toolchain.toml` on submodule bumps.
- Task runner: [`task`](https://taskfile.dev) — config `taskfile.yml` + `taskfiles/`, `.taskrc.yml`.
- Toolchain/env via direnv + `ocx direnv export` (`ocx.toml`).
- Docs: mkdocs-material (`docs/`, `mkdocs.yml`) → GitHub Pages.
- Acceptance harness: pytest under `test/`, driven by `uv` (currently a single smoke test exercising the built binary).
- Unit tests: cargo-nextest (`task rust:test:unit`). Changelog/release: git-cliff (`cliff.toml`). License headers: hawkeye via `task rust:license:check` (`.licenserc.toml`). Supply-chain: `cargo deny` (`deny.toml`).
- Remote: `https://github.com/ocx-sh/ocx-mcp.git`. Submodule remote: `https://github.com/ocx-sh/ocx.git`.

## Key crates (scaffold)
- Runtime/CLI baseline: `tokio` (full), `clap` (derive), `anyhow`, `tracing`.
- **To be added at server implementation**: `rmcp` (MCP SDK) + `serde` (and `serde_json`) for protocol payloads. Transport choice TBD.
- Dep feature lists are copied verbatim from ocx `[workspace.dependencies]` — keep in sync on submodule bumps.

## Dependency model (CRITICAL — read CLAUDE.md "Dependency model" before touching Cargo.toml)
- `ocx_lib = { path = "external/ocx/crates/ocx_lib" }` — **git submodule** `external/ocx`, NOT a published crate. Bumping ocx_lib = bumping the submodule pointer (procedure in README.md).
- `[patch.crates-io]` re-declares ocx's fork patches into the **nested** submodules (`external/ocx/external/rust-oci-client`, `.../docker_credential`). Patches don't travel with path deps; dropping the table silently resolves unpatched crates.io releases.
- Always clone/checkout `--recurse-submodules`.
