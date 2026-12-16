# AI Agent Toolkit

Local-first, MIT-licensed toolkit for reusable AI agent instructions and declarative creative workflows. Built for independent creators and developers who want transparent, reproducible building blocks without requiring a hosted model.

**Status:** early development (0.2.0 snapshot). No adoption, download or external contributor metrics are claimed. Skills are instructions, not working integrations. The planner validates and orders tasks without executing them.

## Quick start

Python 3.10+; no third-party dependencies. Clone this repository and run from its root:

```sh
python -m agent_toolkit list
python -m agent_toolkit validate
python -m agent_toolkit show video-editing
python -m agent_toolkit export
python -m agent_toolkit.plan examples/creative-workflow.json
python -m unittest discover -s tests -v
```

## Available capabilities

- Discover, validate, display and export local Markdown skills as JSON.
- Plan declarative workflows with unique task IDs and explicit dependencies; reject unknown dependencies and cycles.
- Six instruction-based skills: workflow planner, creative quality control, video editing, shot direction, video analysis and local AI diagnostics.

## Roadmap

Blender and ComfyUI MCP integrations, Ollama adapters, OpenCode examples, explicit tool permissions, and actual multi-agent execution are planned, not implemented. See [architecture](docs/architecture.md), [changelog](CHANGELOG.md) and [security guidance](SECURITY.md).

## Contributing

Feedback, reproducible bug reports and focused pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Only publish code and examples you have permission to share.

## License

MIT — [LICENSE](LICENSE).
