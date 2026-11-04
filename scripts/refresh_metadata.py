#!/usr/bin/env python3
"""Pull fresh stars, language, license and archive status for every repo in servers.yaml.

    GITHUB_TOKEN=... python scripts/refresh_metadata.py

A token is optional but lifts the API limit from 60 to 5,000 requests an hour.
Entries with a `path` sit inside a monorepo, so only their star count is updated.
The script exits 1 if any listed repo has been archived or has vanished,
which is the signal to replace or drop that entry.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

import yaml

DATA = pathlib.Path(__file__).resolve().parent.parent / "servers.yaml"
API = "https://api.github.com/repos/"


def fetch(repo: str, token: str | None) -> dict | None:
    req = urllib.request.Request(API + repo, headers={"Accept": "application/vnd.github+json"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        raise


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN")
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    cache: dict[str, dict | None] = {}
    problems: list[str] = []

    for server in data["servers"]:
        repo = server["repo"]
        if repo not in cache:
            cache[repo] = fetch(repo, token)
        meta = cache[repo]

        if meta is None:
            problems.append(f"{server['name']}: {repo} not found")
            continue
        if meta["full_name"].lower() != repo.lower():
            print(f"note: {repo} now redirects to {meta['full_name']}")
        if meta.get("archived"):
            problems.append(f"{server['name']}: {repo} is archived")

        server["stars"] = meta["stargazers_count"]
        if not server.get("path"):
            server["language"] = meta.get("language") or server["language"]
            spdx = (meta.get("license") or {}).get("spdx_id")
            if spdx and spdx != "NOASSERTION":
                server["license"] = spdx

    data["snapshot"] = dt.date.today().isoformat()
    DATA.write_text(
        yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=140),
        encoding="utf-8",
        newline="\n",
    )
    print(f"Refreshed {len(cache)} repos for {len(data['servers'])} entries")

    for line in problems:
        print(f"PROBLEM {line}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
