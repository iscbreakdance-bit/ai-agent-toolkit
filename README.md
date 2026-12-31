# AI Agent Toolkit

Local-first, MIT-licensed toolkit for reusable AI agent instructions, declarative creative workflows and experimental local integrations.

**Status:** 0.3.1 development snapshot. No public adoption metrics are claimed. Skills are instructions; the planner returns task order without executing tasks. External application runtime checks are pending.

## Quick start

Python 3.10+; core has no third-party dependencies. From the repository root:

```sh
python -m agent_toolkit list
python -m agent_toolkit validate
python -m agent_toolkit show video-editing
python -m agent_toolkit export
python -m agent_toolkit.plan examples/creative-workflow.json
python -m unittest discover -s tests -v
```

## Capabilities

- Discover, validate, display and export seven Markdown skills as JSON.
- Validate workflow dependencies and detect cycles.
- Ollama: list models and generate text through loopback HTTP.
- ComfyUI: read-only local service and queue diagnostics.
- Blender: dolly zoom calculator and synthetic animation script.
- Optional MCP stdio server exposing pure planning and camera calculations.

## Documentation

| Guide | Purpose |
| --- | --- |
| [Example use cases](docs/use-cases.md) | Reproducible synthetic demonstrations |
| [Local integrations](docs/local-integrations.md) | Setup and experimental runtime limitations |
| [Architecture](docs/architecture.md) | Component boundaries |
| [Roadmap](docs/roadmap.md) | Proposed development and acceptance criteria |
| [Maintainer checklist](docs/maintainer-checklist.md) | Repository and account security |
| [Changelog](CHANGELOG.md) | Development history |

## Contributions and privacy

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and the [public contribution policy](docs/publication-policy.md). Use generic examples and publish only material you have rights to share.

A lightweight Git-index preflight is available via `python -m agent_toolkit.publication_check`. It is not a substitute for manual review or GitHub secret scanning.

## License

MIT — [LICENSE](LICENSE).
