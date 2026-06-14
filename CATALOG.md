---
title: OCX MCP
description: Model Context Protocol server for OCX registries
keywords: [mcp, model-context-protocol, ocx, server, ai-tools]
---

# OCX MCP

A [Model Context Protocol](https://modelcontextprotocol.io) (MCP) server that
lets AI agents and clients interact with [OCX](https://github.com/ocx-sh/ocx)
registries and packages over MCP.

ocx-mcp is a standalone binary built from the same scaffold as ocx-mirror,
vendoring ocx as a submodule and consuming `ocx_lib` as a path dependency. It
is an early scaffold — the MCP server is not implemented yet, and the exposed
tools, resources, and prompts are still TBD.

```sh
ocx --global add ocx.sh/ocx/mcp
```

## Links

- Documentation: <https://ocx-sh.github.io/ocx-mcp/>
- Source: <https://github.com/ocx-sh/ocx-mcp>
- License: Apache-2.0
