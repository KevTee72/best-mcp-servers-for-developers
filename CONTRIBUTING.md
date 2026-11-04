# Contributing

Suggestions are welcome. The list stays short on purpose, so a new entry has to beat the bar below.

## What gets in

- The server is open source and its repo is public.
- It is not archived and has had commits in the last six months.
- If the vendor ships an official server for the same product, the official one is listed instead.
- It has a documented way to start: a package, a container image or a hosted endpoint.
- It does something a developer would reach for. Novelty servers and thin wrappers around a single API call are left out.

## What gets removed

- The repo is archived, deleted or deprecated by its own maintainers.
- A vendor releases an official server that covers the same ground.

## Adding a server

1. Add an entry to [`servers.yaml`](servers.yaml) under the right `category`:

   ```yaml
   - name: Example MCP
     repo: owner/repo            # GitHub owner and name
     path: src/example           # only when the server lives inside a monorepo
     category: data              # one of the keys under categories
     maintainer: official        # official, reference or community
     runs: local                 # local, remote, or local + remote
     language: TypeScript
     license: MIT
     stars: 0                    # filled in by the refresh script
     start: npx -y example-mcp   # the first command or URL a reader should try
     pick_when: One line on the job this server is the best tool for
   ```

2. Refresh the metadata and rebuild the tables:

   ```bash
   pip install pyyaml
   GITHUB_TOKEN=ghp_your_token python scripts/refresh_metadata.py
   python render_table.py
   ```

3. Open a pull request with both `servers.yaml` and `README.md` changed. CI fails if the README tables do not match the data file.

Write `pick_when` as a situation, not a feature list. "Debugging a slow page with performance traces" tells a reader more than "powerful browser tooling".
