# Architecture

The core has a Markdown skill registry, JSON dependency planner and dependency-free camera calculator. It does not execute workflow tasks. The experimental local HTTP adapter uses fixed loopback ports and allowlisted endpoints. The synthetic Blender script consumes camera keyframes. An optional MCP stdio server exposes two pure calculations, without external application control.

External applications have independent configuration and permissions. Unit tests use synthetic data and mocks; live application and MCP client tests are pending. See [local integrations](local-integrations.md) and [publication policy](publication-policy.md).
