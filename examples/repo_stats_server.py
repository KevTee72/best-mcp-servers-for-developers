"""A small, read only MCP server scoped to one project folder.

    uv run --with fastmcp examples/repo_stats_server.py /path/to/project

It exposes two tools and refuses any path that resolves outside the folder
it was started with, which is the habit worth copying into your own servers.
"""
import sys
from collections import Counter
from pathlib import Path

from fastmcp import FastMCP

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
SKIP = {".git", "node_modules", ".venv", "__pycache__", "dist", "build"}

mcp = FastMCP("repo-stats")


def inside_root(relative: str) -> Path:
    target = (ROOT / relative).resolve()
    if not target.is_relative_to(ROOT):
        raise ValueError(f"{relative} is outside {ROOT}")
    return target


def project_files():
    for path in ROOT.rglob("*"):
        if path.is_file() and not SKIP.intersection(path.relative_to(ROOT).parts):
            yield path


@mcp.tool
def file_types(top: int = 10) -> dict[str, int]:
    """Count files by extension across the project, most common first."""
    counts = Counter(path.suffix or path.name for path in project_files())
    return dict(counts.most_common(top))


@mcp.tool
def read_head(path: str, lines: int = 40) -> str:
    """Return the first lines of a text file inside the project folder."""
    target = inside_root(path)
    with target.open(encoding="utf-8", errors="replace") as handle:
        return "".join(line for _, line in zip(range(min(lines, 400)), handle))


if __name__ == "__main__":
    mcp.run()
