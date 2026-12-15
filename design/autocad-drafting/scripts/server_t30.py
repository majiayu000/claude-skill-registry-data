"""Optional stdio MCP server. Uses the same validation and worker as the CLI."""

from pathlib import Path
import json
import sys
from typing import Literal

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations
from t30 import execute

Mode = Literal["auto", "strict", "detail"]
Discipline = Literal["auto", "architecture", "structure"]
mcp = MCPServer(
    name="autocad-drafting",
    instructions="Use t30_preview offline. Check t30_status before creating an independent drawing. Report native counts, warnings and verification status.",
)
READ = ToolAnnotations(readOnlyHint=True)
CREATE = ToolAnnotations(
    readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False
)


def response(action, **kwargs):
    try:
        obj = execute(action, **kwargs)
    except (ValueError, OSError, TypeError, OverflowError) as exc:
        obj = dict(ok=False, error=str(exc)[:400])
    return json.dumps(obj, ensure_ascii=False, allow_nan=False)


@mcp.tool(annotations=READ)
def t30_status() -> str:
    """Read the active AutoCAD 2024 document, profile and T30 modules without starting CAD."""
    return response("status")


@mcp.tool(annotations=READ)
def t30_preview(spec: dict, discipline: Discipline = "auto", mode: Mode = "auto") -> str:
    """Validate millimetre inputs offline, split disciplines and suggest one tool per original spec subset."""
    return response("preview", spec=spec, discipline=discipline, mode=mode)


@mcp.tool(annotations=CREATE)
def t30_draw_architecture(spec: dict, mode: Mode = "auto") -> str:
    """Create and reopen a separate architectural DWG. Supply walls with start/end/thickness/height, optional openings, notes and dimensions. Use original mm inputs."""
    return response("draw", spec=spec, discipline="architecture", mode=mode)


@mcp.tool(annotations=CREATE)
def t30_draw_structure(spec: dict, mode: Mode = "auto") -> str:
    """Create and reopen a separate structural DWG. Supply columns, beams, slabs and/or footings in mm. Slabs and footings are CAD outlines."""
    return response("draw", spec=spec, discipline="structure", mode=mode)


if __name__ == "__main__":
    mcp.run(transport="stdio")
