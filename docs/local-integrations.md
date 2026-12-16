# Local integrations — experimental demonstrations

All examples are newly written and use synthetic input. No real production files, private repositories or account credentials are required.

## Ollama

Start Ollama on 127.0.0.1:11434 and install a genuinely local model. Disable cloud features in Ollama before submitting sensitive content: loopback alone does not establish where a server performs inference. Use nonsensitive sample prompts because command-line arguments may appear in shell history.

```sh
python -m agent_toolkit.local_ai ollama-models
python -m agent_toolkit.local_ai ollama-generate --model YOUR_LOCAL_MODEL --prompt "Draft a three-shot plan for a fictional product"
```

## ComfyUI

Start a local server on 127.0.0.1:8188, then run:

```sh
python -m agent_toolkit.local_ai comfy-status
```

Reads service and queue status; does not submit jobs, interrupt work or download images.

## Blender

The calculator uses a pinhole camera approximation, keeping focal length divided by subject distance constant. Real lens limits and focus breathing are not simulated.

```sh
python -m agent_toolkit.camera --start-distance 4 --end-distance 8 --start-focal 28 --steps 49
blender --background --factory-startup --python-exit-code 1 --python examples/blender/dolly_zoom_demo.py -- --output dolly-demo.blend
```

The demo builds a synthetic scene in a fresh Blender process and saves a new file without overwriting an existing one. No rendering is triggered. Blender runtime checks are pending.

## MCP

Install the optional SDK into a virtual environment:

```sh
python -m pip install -r requirements-mcp.txt
python -m agent_toolkit.mcp_server
```

Configure an MCP client to launch the Python interpreter with arguments ["-m", "agent_toolkit.mcp_server"] and the repository root as working directory. The stdio server exposes dependency ordering and camera math only. It does not invoke applications, run shell commands or read arbitrary files. Client interoperability remains unverified.

## References

- [Ollama generate API](https://docs.ollama.com/api/generate)
- [ComfyUI server routes](https://docs.comfy.org/development/comfyui-server/comms_routes)
- [Blender Python API](https://docs.blender.org/api/current/)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
