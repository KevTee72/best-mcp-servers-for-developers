#!/usr/bin/env bash
# Add a starter set of MCP servers to Claude Code.
# Run from the root of a project. --scope project writes them to .mcp.json
# so everyone who clones the repo gets the same servers.
set -euo pipefail

# Docs for the library versions this project actually uses
claude mcp add --scope project --transport http context7 https://mcp.context7.com/mcp

# Browser testing and frontend debugging
claude mcp add --scope project playwright -- npx @playwright/mcp@latest
claude mcp add --scope project chrome-devtools -- npx -y chrome-devtools-mcp@latest

# GitHub, hosted. Uses a fine grained token from your environment, kept out of .mcp.json
claude mcp add --scope user --transport http github https://api.githubcopilot.com/mcp/ \
  --header "Authorization: Bearer ${GITHUB_PAT:?set GITHUB_PAT to a fine grained token first}"

claude mcp list
