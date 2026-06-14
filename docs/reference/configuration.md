# Configuration Reference

!!! warning "Not yet defined"
    Server configuration is **TBD**. The MCP server is not implemented yet, so there is nothing to configure today.

Once the server lands, this page will document its configuration surface, which is expected to cover:

- **Transport** — stdio vs. HTTP/SSE (not yet decided).
- **Registry endpoints** — which OCX registries the server operates against.
- **Authentication** — how the server authenticates to registries. This is expected to follow [OCX][ocx] conventions, including the Docker credential fallback (see the [Environment reference][ref-environment]).

For now the only working command is `ocx-mcp --version`.

<!-- external -->
[ocx]: https://github.com/ocx-sh/ocx

<!-- internal -->
[ref-environment]: ./environment.md
