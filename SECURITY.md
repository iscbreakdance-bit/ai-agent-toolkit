# Security policy

This early-stage toolkit does not execute skill instructions or workflow tasks. Treat third-party instructions as untrusted. Local HTTP clients use fixed loopback addresses and approved endpoints, without following redirects. A local model server may still access external services depending on its configuration; never send sensitive prompts unless that configuration has been verified.

The optional MCP server exposes calculations only. The Blender example runs in a fresh background process and writes a new explicitly selected file. No security audit or production-readiness guarantee is claimed.

Report suspected vulnerabilities privately using GitHub private vulnerability reporting if enabled, or request a private channel without disclosing exploit details. See [public contribution policy](docs/publication-policy.md).
