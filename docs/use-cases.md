# Example use cases

All scenarios are fictional and use generic or synthetic inputs.

## Plan a short product video

Use the workflow planner to arrange a brief, shot planning, editing, review and export in dependency order:

```sh
python -m agent_toolkit.plan examples/creative-workflow.json
python -m agent_toolkit show shot-director
python -m agent_toolkit show creative-quality-control
```

The planner produces a task order, not a completed video. The skills are instructions for a human or compatible agent.

## Calculate a dolly zoom

```sh
python -m agent_toolkit.camera --start-distance 4 --end-distance 8 --start-focal 28 --steps 49
```

This synthetic example changes camera distance from 4 to 8 metres while increasing focal length from 28 to 56 mm. It demonstrates approximate constant framing, not a physical lens simulation.

## Diagnose local AI services

With the appropriate services running locally, list installed models or read ComfyUI queue status:

```sh
python -m agent_toolkit.local_ai ollama-models
python -m agent_toolkit.local_ai comfy-status
```

These examples do not upload media, submit ComfyUI jobs, or download models. External application configuration and live integration remain the operator's responsibility.

## Integrate a calculation tool

The optional MCP server offers workflow ordering and dolly-zoom calculations through stdio. See [integration instructions](local-integrations.md). It does not provide arbitrary shell execution or file access.
