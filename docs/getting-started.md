# Getting Started

`ocx-mcp` is an early scaffold. This page covers what works today, what does not yet, and how to build it from source.

!!! warning "Not yet implemented"
    The MCP server is not implemented. There is no `serve` entrypoint yet, and no MCP client can connect. The only working command is `ocx-mcp --version`.

## Install via ocx {#install}

`ocx-mcp` is distributed as an OCX package:

```sh
ocx --global add ocx.sh/ocx/mcp
```

## Run the server {#run}

The server entrypoint is **TBD** — it is not implemented yet. For now, the binary only reports its version:

```sh
ocx-mcp --version
```

Once the server lands, this section will document how to start it and which [transport][mcp] (stdio vs. HTTP/SSE) it uses. That choice is not decided yet.

## Wire up an MCP client {#client}

There is nothing to connect to yet. Once the server is implemented, this section will show how to register `ocx-mcp` with an [MCP][mcp] client (for example, by pointing the client at the `ocx-mcp` command over stdio) and how to discover the tools and resources it exposes.

The intended SDK is [`rmcp`][rmcp], the MCP Rust SDK.

## Building from source {#build}

This repository vendors ocx as a git submodule (`external/ocx`) and consumes `ocx_lib` as a path dependency into it — clone recursively:

```sh
git clone --recurse-submodules https://github.com/ocx-sh/ocx-mcp.git
```

Toolchain bootstraps via [direnv][direnv] + `ocx direnv export` (see `ocx.toml`). Common tasks:

```sh
task            # fast check (fmt, clippy, cargo check)
task verify     # full gate (lint, licenses, build, unit + acceptance tests)
task test       # acceptance smoke test (runs the built binary)
task docs:serve # preview the docs site locally
```

## Next steps {#next}

- [Configuration reference][ref-configuration] — planned server configuration.
- [Tools reference][ref-tools] — planned MCP tools and resources.
- [Environment reference][ref-environment] — environment variables read by `ocx-mcp`.

<!-- external -->
[mcp]: https://modelcontextprotocol.io
[rmcp]: https://github.com/modelcontextprotocol/rust-sdk
[direnv]: https://direnv.net

<!-- internal -->
[ref-configuration]: ./reference/configuration.md
[ref-tools]: ./reference/tools.md
[ref-environment]: ./reference/environment.md
