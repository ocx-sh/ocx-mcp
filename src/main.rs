// SPDX-License-Identifier: Apache-2.0
// Copyright 2026 The OCX Authors

//! ocx-mcp: Model Context Protocol server for OCX registries.
//!
//! Scaffold only — the MCP server is not implemented yet. This binary parses
//! its CLI and reports its version so the build, release, and smoke-test
//! pipeline are exercised end to end before the server lands.

// Anchor the [patch.crates-io] fork patches: keeping ocx_lib in the dependency
// graph ensures oci-client / docker_credential resolve to the vendored forks
// (CI asserts this via `cargo tree -i oci-client`). Replace this with real use
// once the MCP server consumes ocx_lib's registry/package primitives.
use ocx_lib as _;

use clap::Parser;

/// Model Context Protocol server for OCX registries.
#[derive(Parser)]
#[command(name = "ocx-mcp", version)]
struct Cli {}

fn main() {
    let Cli {} = Cli::parse();
    // TODO: MCP server entrypoint (rmcp).
    eprintln!("ocx-mcp is a scaffold; the MCP server is not implemented yet");
}

#[cfg(test)]
mod tests {
    use super::Cli;
    use clap::CommandFactory;

    /// Validates the derived clap command tree (catches conflicting flags,
    /// bad arg definitions). Also gives the unit-test gate a test to run while
    /// the crate is a scaffold.
    #[test]
    fn cli_definition_is_valid() {
        Cli::command().debug_assert();
    }
}
