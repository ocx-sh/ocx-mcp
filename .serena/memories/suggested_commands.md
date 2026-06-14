# Suggested Commands

Run `task --list` for the full set. Key tasks:

| Command | Purpose |
|---------|---------|
| `task` | fast check (default): fmt check + clippy + `cargo check` |
| `task rust:verify` | Rust loop gate: format check + clippy + license + build + unit tests |
| `task verify` | Full pre-merge gate (lint + license + build + unit tests + acceptance) |
| `task rust:test:unit` | unit tests only (cargo-nextest) |
| `task rust:format:apply` / `:check` | apply / check `cargo fmt` |
| `task rust:clippy:fix` / `:check` | clippy |
| `task rust:license:format` / `:check` | add / check SPDX license headers (required on every source file) |
| `task test` (= `test:default`) | acceptance smoke test: builds binary + runs pytest |
| `task test:parallel` / `test:quick` | parallel acceptance (`:quick` = no rebuild) |
| `task run -- <args>` | build & run the binary |
| `task docs:serve` / `docs:build` | mkdocs site |
| `task ocx:index-update` | refresh the repo's ocx index lock |
| `task release:prepare` | compute version, changelog, verify (human commits+tags+pushes) |

Build / run directly:
```sh
cargo build --locked
./target/release/ocx-mcp --version
```

Single acceptance test:
```sh
cd test && uv run pytest tests/test_smoke.py -v
```

Bump the `ocx_lib` submodule (`external/ocx`):
```sh
git -C external/ocx fetch origin && git -C external/ocx checkout origin/main
git -C external/ocx submodule update --init --recursive   # nested fork submodules
cargo update -p ocx_lib                                    # if the version changed
task verify
git add external/ocx Cargo.lock && git commit -m "chore(deps): bump external/ocx"
```
Keep `rust-toolchain.toml` channel and `Cargo.toml` dep feature lists in sync with `external/ocx`; keep `[patch.crates-io]` pointing at the nested fork submodules.

System: Linux. Standard GNU coreutils/git. `rtk` proxy rewrites many shell commands transparently (token-optimized; see `~/.claude/RTK.md`).
