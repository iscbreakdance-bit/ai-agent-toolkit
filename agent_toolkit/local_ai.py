"""Minimal loopback clients for Ollama and ComfyUI."""
import argparse
import http.client
import json

ENDPOINTS = {(11434, "/api/tags"), (11434, "/api/generate"),
             (8188, "/system_stats"), (8188, "/prompt")}
MAX_BYTES = 8 * 1024 * 1024

def request_json(port, path, payload=None):
    if (port, path) not in ENDPOINTS:
        raise ValueError("Unsupported endpoint")
    if (payload is not None) != (path == "/api/generate"):
        raise ValueError("Invalid request method")
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=120)
    try:
        body = None if payload is None else json.dumps(payload).encode("utf-8")
        conn.request("GET" if body is None else "POST", path, body=body,
                     headers={"Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise RuntimeError(f"Local service returned HTTP {response.status}")
        raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("Response exceeds limit")
        result = json.loads(raw)
        if not isinstance(result, dict):
            raise ValueError("Expected a JSON object")
        return result
    finally:
        conn.close()

def list_models():
    models = request_json(11434, "/api/tags").get("models")
    if not isinstance(models, list):
        raise ValueError("Invalid model list")
    return [m["name"] for m in models if isinstance(m, dict)
            and isinstance(m.get("name"), str)]

def generate(model, prompt):
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Nonempty prompt required")
    if not isinstance(model, str) or model not in list_models():
        raise ValueError("Select an installed model")
    result = request_json(11434, "/api/generate",
                          {"model": model, "prompt": prompt, "stream": False})
    if result.get("done") is not True or not isinstance(result.get("response"), str):
        raise ValueError("Incomplete generation")
    return result["response"]

def comfy_status():
    stats = request_json(8188, "/system_stats")
    queue = request_json(8188, "/prompt").get("exec_info", {})
    devices = stats.get("devices", [])
    return {"reachable": True, "device_count": len(devices) if isinstance(devices, list) else None,
            "queue_remaining": queue.get("queue_remaining") if isinstance(queue, dict) else None}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("ollama-models")
    gen = sub.add_parser("ollama-generate")
    gen.add_argument("--model", required=True)
    gen.add_argument("--prompt", required=True)
    sub.add_parser("comfy-status")
    args = parser.parse_args()
    try:
        if args.command == "ollama-models":
            print(json.dumps(list_models(), indent=2))
        elif args.command == "comfy-status":
            print(json.dumps(comfy_status(), indent=2))
        else:
            print(generate(args.model, args.prompt))
    except (ValueError, OSError, RuntimeError, http.client.HTTPException) as exc:
        parser.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
