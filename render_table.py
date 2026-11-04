#!/usr/bin/env python3
"""Rebuild the catalog section of README.md from servers.yaml.

    python render_table.py          rewrite README.md in place
    python render_table.py --check  exit 1 if README.md is out of date (used in CI)
"""
from __future__ import annotations

import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent
README = ROOT / "README.md"
DATA = ROOT / "servers.yaml"
START = "<!-- CATALOG:START -->"
END = "<!-- CATALOG:END -->"

MAINTAINER = {
    "official": "Vendor",
    "reference": "MCP project",
    "community": "Community",
}


def source_url(server: dict) -> str:
    base = f"https://github.com/{server['repo']}"
    return f"{base}/tree/main/{server['path']}" if server.get("path") else base


def fmt_stars(n: int) -> str:
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def cell(text: str) -> str:
    # A pipe inside a cell would split the column.
    return str(text).replace("|", "\\|")


def render(data: dict) -> str:
    by_category: dict[str, list[dict]] = {}
    for server in data["servers"]:
        by_category.setdefault(server["category"], []).append(server)

    known = {c["key"] for c in data["categories"]}
    stray = sorted(set(by_category) - known)
    if stray:
        sys.exit(f"servers.yaml uses unknown categories: {', '.join(stray)}")

    lines: list[str] = []
    for category in data["categories"]:
        # Monorepo entries borrow the parent repo's stars, so they sort after standalone repos.
        rows = sorted(
            by_category.get(category["key"], []),
            key=lambda s: (bool(s.get("path")), -s["stars"]),
        )
        if not rows:
            continue
        lines += [
            f"### {category['title']}",
            "",
            category["blurb"].strip(),
            "",
            "| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |",
            "|---|---|---|---|---|---|---:|",
        ]
        for s in rows:
            lines.append(
                f"| [{cell(s['name'])}]({source_url(s)}) "
                f"| {MAINTAINER[s['maintainer']]} "
                f"| {s['runs']} "
                f"| {s['language']}, {s['license']} "
                f"| `{cell(s['start'])}` "
                f"| {cell(s['pick_when'])} "
                f"| {fmt_stars(s['stars'])}{' (parent repo)' if s.get('path') else ''} |"
            )
        lines.append("")

    lines.append(
        f"_{len(data['servers'])} entries. Stars, language and license come from the GitHub API, "
        f"snapshot {data['snapshot']}. Entries inside a monorepo show the parent repo's stars and sort last in their table._"
    )
    return "\n".join(lines)


def main() -> int:
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    readme = README.read_text(encoding="utf-8")
    head, sep, rest = readme.partition(START)
    _, sep2, tail = rest.partition(END)
    if not sep or not sep2:
        sys.exit(f"README.md is missing the {START} / {END} markers")

    updated = f"{head}{START}\n{render(data)}\n{END}{tail}"

    if "--check" in sys.argv:
        if updated != readme:
            print("README.md catalog is out of date. Run: python render_table.py")
            return 1
        print("README.md catalog matches servers.yaml")
        return 0

    README.write_text(updated, encoding="utf-8", newline="\n")
    print(f"Rendered {len(data['servers'])} servers into README.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
