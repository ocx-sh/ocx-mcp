# ocx-mcp

The [Model Context Protocol][mcp] (MCP) is an open protocol that lets AI agents and clients call tools, read resources, and reuse prompts exposed by a server over a standard interface.

`ocx-mcp` is an MCP server that exposes [OCX][ocx] registry and package operations over that protocol, so an AI agent can interact with OCX registries and packages without shelling out to the `ocx` binary directly. It is a standalone binary built from the same scaffold as [ocx-mirror][ocx-mirror], vendoring ocx as a submodule and consuming `ocx_lib` as a path dependency.

!!! warning "Early scaffold"
    The MCP server is **not implemented yet**. The exposed tools, resources, and prompts are TBD, and the transport (stdio vs. HTTP/SSE) is not decided. Today the binary only answers `ocx-mcp --version`. The bullets below describe the intended direction, not shipped behavior.

## Highlights

- **MCP server for OCX** _(planned)_ — expose registry and package operations to MCP-capable agents and clients.
- **Built on `rmcp`** _(planned)_ — the server is intended to use [`rmcp`][rmcp], the MCP Rust SDK.
- **Transport** _(TBD)_ — stdio vs. HTTP/SSE is not yet decided.
- **Tools, resources, prompts** _(TBD)_ — the concrete MCP surface is not defined yet.

## Usage

`ocx-mcp` is distributed as an OCX package:

```sh
ocx --global add ocx.sh/ocx/mcp

ocx-mcp --version   # the only working command in the current scaffold
```

The server entrypoint is not implemented yet — see [Getting Started][getting-started] for the current state and how to build from source.

## Links

- [Getting Started][getting-started] — install, current state, and building from source.
- [Configuration reference][ref-configuration] — planned server configuration.
- [Tools reference][ref-tools] — planned MCP tools and resources.
- [Environment reference][ref-environment] — environment variables read by `ocx-mcp`.
- Source: <https://github.com/ocx-sh/ocx-mcp>

<!-- external -->
[mcp]: https://modelcontextprotocol.io
[rmcp]: https://github.com/modelcontextprotocol/rust-sdk
[ocx]: https://github.com/ocx-sh/ocx
[ocx-mirror]: https://github.com/ocx-sh/ocx-mirror

<!-- internal -->
[getting-started]: ./getting-started.md
[ref-configuration]: ./reference/configuration.md
[ref-tools]: ./reference/tools.md
[ref-environment]: ./reference/environment.md
