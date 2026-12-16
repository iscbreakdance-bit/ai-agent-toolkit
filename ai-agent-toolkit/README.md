# AI Agent Toolkit

A local-first, open-source starter toolkit for reusable AI agent instructions and creative workflows. The goal is to make structured, reproducible AI-assisted work more accessible to independent developers and creators.

**Status:** initial prototype (0.1.0). No public adoption metrics are claimed. This project currently provides a skill registry and three instruction-based skills; it does not yet implement model orchestration, MCP servers or media processing.

## Quick start

Requires Python 3.10+; no third-party dependencies. Run from the repository root:

```sh
python -m agent_toolkit list
python -m agent_toolkit validate
python -m agent_toolkit show video-editing
python -m agent_toolkit export
python -m unittest discover -s tests -v
```

Skills use a simple `skills/<name>/SKILL.md` convention with `name` and `description` front matter. The CLI validates the supported metadata subset and exports instructions as JSON. It does not execute instructions, call models or access the network. Review instructions before passing them to any agent.

## Included skills

- `workflow-planner`: dependency-aware planning and verification.
- `creative-quality-control`: structured creative review.
- `video-editing`: edit planning and export checks.

## Roadmap

- Add documented MCP integrations for Blender and ComfyUI.
- Add local model adapters for Ollama and interoperability examples for OpenCode.
- Expand the skill library with shot direction, video analysis and 3D workflows.
- Add explicit tool permissions, orchestration and integration tests.

Roadmap items are planned, not implemented. Feedback and contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
