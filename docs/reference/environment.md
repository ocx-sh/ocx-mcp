# Environment Reference

Environment variables read by `ocx-mcp`. None of these are read by the `ocx` binary itself; for OCX's own variables see the [OCX environment reference][ocx-env].

!!! warning "Early scaffold"
    The MCP server is not implemented yet. No `OCX_MCP_*` variables are defined today — the prefix below is reserved for future server configuration.

## Variables read by ocx-mcp {#read-by-ocx-mcp}

### `OCX_MCP_*` (reserved) {#ocx-mcp-prefix}

The `OCX_MCP_*` prefix is **reserved** for server configuration (for example, transport selection and registry endpoints). No variables under this prefix are defined yet. They will be documented here as the server is implemented.

## Registry authentication {#auth}

Registry authentication follows [OCX][ocx] conventions. Credentials from `docker login <registry>` are picked up automatically through OCX's Docker credential fallback — `ocx-mcp` does not define its own registry credential variables.

See the [OCX environment reference][ocx-env] for the `OCX_*` variables that govern registry configuration and credential resolution.

<!-- external -->
[ocx]: https://github.com/ocx-sh/ocx
[ocx-env]: https://ocx.sh/docs/reference/environment
