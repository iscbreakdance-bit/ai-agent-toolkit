"""Optional MCP v1 stdio server for pure calculations."""
from mcp.server.fastmcp import FastMCP
from agent_toolkit.plan import order_tasks
from agent_toolkit.camera import dolly_zoom

server = FastMCP("AI Agent Toolkit")

@server.tool()
def plan_workflow(tasks: list[dict]) -> list[str]:
    """Validate task dependencies and return order, without execution."""
    if len(tasks) > 250:
        raise ValueError("Maximum 250 tasks")
    return order_tasks({"tasks": tasks})

@server.tool()
def plan_dolly_zoom(start_distance_m: float, end_distance_m: float,
                    start_focal_mm: float, steps: int = 25) -> list[dict]:
    """Compute approximate constant-framing camera keyframes."""
    if steps > 250:
        raise ValueError("Maximum 250 frames")
    return dolly_zoom(start_distance_m, end_distance_m, start_focal_mm, steps)

if __name__ == "__main__":
    server.run(transport="stdio")
