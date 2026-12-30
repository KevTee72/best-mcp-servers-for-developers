# Best MCP Servers for Developers

The [Model Context Protocol](https://modelcontextprotocol.io) is how coding agents such as Claude Code, Cursor, VS Code Copilot and Windsurf reach things outside the chat window: your repo, a browser, a database, a cloud account. One server exposes a set of tools, and any MCP client can call them.

There are thousands of servers now, and most of them are weekend experiments. This repo is the opposite of a dump of everything. It is a short catalog of servers a working developer can install today, with the command to start each one and a one line reason to pick it.

**What made the cut**

- Open source, with a public repo you can read before you run it.
- Not archived, and still receiving commits.
- When a vendor ships an official server, that one is listed instead of the community clones.
- A clear way to start it: a package, a container or a hosted endpoint.

The catalog lives in [`servers.yaml`](servers.yaml). The tables below are generated from it by [`render_table.py`](render_table.py), and [`scripts/refresh_metadata.py`](scripts/refresh_metadata.py) pulls fresh stars, licenses and archive status from the GitHub API, so the list can be checked instead of trusted.

## Contents

- [If you only install five](#if-you-only-install-five)
- [Local, remote, or both](#local-remote-or-both)
- [The catalog](#the-catalog)
- [Wiring a server into your client](#wiring-a-server-into-your-client)
- [Before you connect anything](#before-you-connect-anything)
- [Write your own in 30 lines](#write-your-own-in-30-lines)
- [Keeping the list honest](#keeping-the-list-honest)

## If you only install five

| Job | Server | Why this one |
|---|---|---|
| Work with your repos | [GitHub MCP Server](https://github.com/github/github-mcp-server) | Official, hosted, and split into toolsets so you only load what you use |
| Stop outdated API calls | [Context7](https://github.com/upstash/context7) | Fetches docs for the library version you actually run |
| Test what you built | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Reads the page through the accessibility tree, which is cheaper and steadier than screenshots |
| Find out why a page is slow | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Network, console and performance traces from the real Chrome tooling |
| Look at your data | Your database vendor's server, read only | [Supabase](https://github.com/supabase/mcp), [Neon](https://github.com/neondatabase/mcp-server-neon) and [MongoDB](https://github.com/mongodb-js/mongodb-mcp-server) all ship a read only switch |

Every tool a server exposes adds its name and description to the model's context, so five focused servers usually beat twenty idle ones.

## Local, remote, or both

The **Runs** column in the catalog tells you where the server process lives.

- **local** means your client starts the server as a child process and talks to it over stdio. Your credentials stay on your machine, and the server can touch local files.
- **remote** means a hosted HTTP endpoint run by the vendor. Nothing to install, sign in with OAuth, updates arrive without you doing anything. You are trusting the vendor with the traffic.
- **local + remote** means both options are documented. The **Start with** column shows the one most people should try first.

## The catalog

<!-- CATALOG:START -->
### Reference servers

Maintained by the MCP project in `modelcontextprotocol/servers`. They are small and readable, and they show how a well behaved server is shaped. The older reference servers for GitHub, Postgres, Slack and Puppeteer were archived once vendors shipped their own, so look for those under the vendor sections below.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [Filesystem](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) | MCP project | local | TypeScript, MIT | `npx -y @modelcontextprotocol/server-filesystem <dir>` | An agent needs read and write access limited to the folders you list | 93.3k (parent repo) |
| [Git](https://github.com/modelcontextprotocol/servers/tree/main/src/git) | MCP project | local | Python, MIT | `uvx mcp-server-git` | You want log, diff, blame and commit on a local repo without shell access | 93.3k (parent repo) |
| [Fetch](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch) | MCP project | local | Python, MIT | `uvx mcp-server-fetch` | You need a page turned into clean markdown and nothing more | 93.3k (parent repo) |
| [Memory](https://github.com/modelcontextprotocol/servers/tree/main/src/memory) | MCP project | local | TypeScript, MIT | `npx -y @modelcontextprotocol/server-memory` | Facts about a project should survive between sessions as a small knowledge graph | 93.3k (parent repo) |
| [Sequential Thinking](https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking) | MCP project | local | TypeScript, MIT | `npx -y @modelcontextprotocol/server-sequential-thinking` | A model rushes multi step problems and needs a scratchpad it can revise | 93.3k (parent repo) |

### Code, repos and work tracking

Servers that let an agent read code it did not write, open issues and pull requests, and keep the ticket in sync with the branch.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | Vendor | local + remote | Go, MIT | `https://api.githubcopilot.com/mcp/` | Issues, PRs, Actions runs and code search across GitHub, with toolsets you switch on one by one | 35.6k |
| [Serena](https://github.com/oraios/serena) | Community | local | Python, MIT | `uv tool install -p 3.13 serena-agent` | Large codebases where symbol level search and edits beat grepping whole files | 32.6k |
| [GitMCP](https://github.com/idosal/git-mcp) | Community | remote | TypeScript, Apache-2.0 | `https://gitmcp.io/OWNER/REPO` | You want the docs and README of any public repo as context, with zero install | 8.6k |
| [MCP Atlassian](https://github.com/sooperset/mcp-atlassian) | Community | local | Python, MIT | `uvx mcp-atlassian` | Your Jira or Confluence is Server or Data Center, which the cloud endpoint does not cover | 6.3k |
| [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp) | Vendor | local + remote | TypeScript, MIT | `npx -y @azure-devops/mcp <org>` | Work items, repos, pipelines and wikis live in Azure DevOps | 2.1k |
| [Atlassian Rovo MCP](https://github.com/atlassian/atlassian-mcp-server) | Vendor | remote | Python, Apache-2.0 | `https://mcp.atlassian.com/v1/mcp` | Jira and Confluence in Atlassian Cloud, signed in with OAuth | 1.2k |

### Docs and design context

The fix for an agent that writes code against an API version from two years ago. These servers pull current docs, design files and wiki pages into the context window on demand.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [Context7](https://github.com/upstash/context7) | Vendor | local + remote | TypeScript, MIT | `https://mcp.context7.com/mcp` | The model keeps calling functions that were renamed or removed in the library version you use | 67.2k |
| [Figma Context MCP](https://github.com/GLips/Figma-Context-MCP) | Community | local | TypeScript, MIT | `npx -y figma-developer-mcp --stdio` | Turning a Figma frame into components, with layout and styles trimmed to what matters | 16.5k |
| [Notion MCP](https://github.com/makenotion/notion-mcp-server) | Vendor | local + remote | TypeScript, MIT | `npx -y @notionhq/notion-mcp-server` | Specs and runbooks live in Notion. Notion now steers people to its hosted endpoint, so try that first | 4.8k |
| [MarkItDown MCP](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp) | Vendor | local | Python, MIT | `pip install markitdown-mcp` | PDFs, Word files, slides and spreadsheets need to become markdown before the model reads them | 205.5k (parent repo) |

### Browser automation and frontend debugging

Drive a real browser, read the console, record a performance trace. The two vendor servers here cover most frontend work between them.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Vendor | local | TypeScript, BSD-3-Clause | `npx -y chrome-devtools-mcp@latest` | Debugging a slow or broken page with network logs, console output and performance traces | 65.0k |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Vendor | local | TypeScript, Apache-2.0 | `npx @playwright/mcp@latest` | Clicking through a flow and writing tests from it, driven by accessibility snapshots instead of screenshots | 41.7k |
| [Chrome MCP Server](https://github.com/hangwin/mcp-chrome) | Community | local | TypeScript, MIT | `npm i -g mcp-chrome-bridge` | The agent should work inside the Chrome profile you already have open, as an extension | 12.6k |

### Web search and data extraction

Search APIs and crawlers built for agents. Each needs an API key from its provider, and most offer a hosted endpoint so nothing runs on your machine.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [Apify MCP](https://github.com/apify/apify-mcp-server) | Vendor | local + remote | TypeScript, MIT | `https://mcp.apify.com` | A ready made scraper already exists in the Apify Store for the site you need | 23.2k |
| [Firecrawl MCP](https://github.com/firecrawl/firecrawl-mcp-server) | Vendor | local + remote | JavaScript, MIT | `npx -y firecrawl-mcp` | Crawling a whole docs site or turning messy pages into structured output | 8.2k |
| [Exa MCP](https://github.com/exa-labs/exa-mcp-server) | Vendor | remote | TypeScript, MIT | `https://mcp.exa.ai/mcp` | Semantic search for code examples, papers and company research | 5.4k |
| [Tavily MCP](https://github.com/tavily-ai/tavily-mcp) | Vendor | local + remote | TypeScript, MIT | `https://mcp.tavily.com/mcp` | Search plus extract, map and crawl behind one key, tuned for research agents | 2.6k |
| [Brave Search MCP](https://github.com/brave/brave-search-mcp-server) | Vendor | local | TypeScript, MIT | `npx -y @brave/brave-search-mcp-server` | Plain web, news and image search from an independent index | 1.7k |

### Databases and vector stores

Query, inspect and tune data stores. Start every one of these in read only mode and only widen access once you trust the workflow.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) | Vendor | local | Go, Apache-2.0 | `toolbox --prebuilt=postgres` | You want SQL tools defined in a tools.yaml file across Postgres, MySQL, BigQuery, Spanner and more | 17.4k |
| [Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp) | Community | local | Python, MIT | `postgres-mcp --access-mode=restricted` | Index tuning, EXPLAIN plans and health checks, not just running queries | 3.6k |
| [Supabase MCP](https://github.com/supabase/mcp) | Vendor | remote | TypeScript, Apache-2.0 | `https://mcp.supabase.com/mcp?read_only=true` | A Supabase project, scoped to one project ref and read only | 3.1k |
| [MySQL MCP](https://github.com/benborla/mcp-server-mysql) | Community | local | JavaScript, MIT | `npx @benborla29/mcp-server-mysql` | MySQL access that stays read only unless you opt in to writes per operation | 2.2k |
| [Qdrant MCP](https://github.com/qdrant/mcp-server-qdrant) | Vendor | local | Python, Apache-2.0 | `uvx mcp-server-qdrant` | A semantic memory the agent writes to with qdrant-store and reads with qdrant-find | 1.6k |
| [MongoDB MCP](https://github.com/mongodb-js/mongodb-mcp-server) | Vendor | local | TypeScript, Apache-2.0 | `npx -y mongodb-mcp-server@latest --readOnly` | Querying collections and managing Atlas clusters from the editor | 1.2k |
| [Neon MCP](https://github.com/neondatabase/mcp-server-neon) | Vendor | remote | TypeScript, MIT | `https://mcp.neon.tech/mcp` | Branch a Neon database, test a migration on the branch, then throw it away | 674 |
| [Redis MCP](https://github.com/redis/mcp-redis) | Vendor | local | Python, MIT | `uvx --from redis-mcp-server@latest redis-mcp-server` | Inspecting keys, streams and vector indexes in Redis | 655 |

### Cloud and infrastructure

Official servers from the cloud and infrastructure vendors. Scope the credentials you hand them as tightly as you would for a CI job.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [AWS MCP Servers](https://github.com/awslabs/mcp) | Vendor | local | Python, Apache-2.0 | `uvx awslabs.<server-name>@latest` | AWS docs, CDK, cost, and per service servers, each installed on its own | 10.1k |
| [Cloudflare MCP Servers](https://github.com/cloudflare/mcp-server-cloudflare) | Vendor | remote | TypeScript, Apache-2.0 | `https://docs.mcp.cloudflare.com/mcp` | Workers, DNS analytics, logs and Radar, one hosted endpoint per product | 4.6k |
| [Kubernetes MCP Server](https://github.com/containers/kubernetes-mcp-server) | Community | local | Go, Apache-2.0 | `npx -y kubernetes-mcp-server@latest` | Talking to Kubernetes or OpenShift through the API directly, with no kubectl wrapper underneath. Set read_only in its config | 2.4k |
| [Docker MCP Gateway](https://github.com/docker/mcp-gateway) | Vendor | local | Go, MIT | `docker mcp gateway run` | Running other MCP servers inside containers, managed from one catalog | 1.7k |
| [Terraform MCP Server](https://github.com/hashicorp/terraform-mcp-server) | Vendor | local | Go, MPL-2.0 | `docker run -i --rm hashicorp/terraform-mcp-server` | Writing Terraform against current provider and module docs from the registry | 1.6k |
| [Azure MCP Server](https://github.com/microsoft/mcp/tree/main/servers/Azure.Mcp.Server) | Vendor | local | C#, MIT | `npx -y @azure/mcp@latest server start` | Storage, Cosmos DB, Key Vault, monitoring and more across Azure subscriptions | 4.0k (parent repo) |

### Observability and payments

Look at errors, dashboards and logs, or test a payments flow, without leaving the editor.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [Grafana MCP](https://github.com/grafana/mcp-grafana) | Vendor | local | Go, Apache-2.0 | `docker run --rm -i grafana/mcp-grafana -t stdio` | Searching dashboards and querying Prometheus and Loki during an incident | 3.8k |
| [Stripe MCP](https://github.com/stripe/ai) | Vendor | remote | JavaScript, MIT | `https://mcp.stripe.com` | Building and testing a payments integration against Stripe's API and docs, with OAuth | 2.2k |
| [Sentry MCP](https://github.com/getsentry/toolkit) | Vendor | local + remote | TypeScript, Apache-2.0 | `https://mcp.sentry.dev/mcp` | Pulling a stack trace and its context into the session where you fix the bug | 1.0k |

### Desktop apps, notebooks and automation

Bridges into tools that were never built with an API in mind, from a local terminal to Blender, Unity and Jupyter.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [Blender MCP](https://github.com/ahujasid/mcp-for-blender) | Community | local | Python, GPL-3.0 | `uvx blender-mcp` | Building and editing 3D scenes in Blender from prompts, via a Blender add on | 42.6k |
| [n8n MCP](https://github.com/czlonkowski/n8n-mcp) | Community | local | TypeScript, MIT | `npx n8n-mcp` | Designing n8n workflows with node docs and validation the model would otherwise guess at | 23.5k |
| [Unity MCP](https://github.com/CoplayDev/unity-mcp) | Community | local | C#, MIT | `Unity Package Manager, add from git URL` | Managing assets, scenes and scripts in the Unity Editor | 17.2k |
| [Desktop Commander](https://github.com/wonderwhy-er/DesktopCommanderMCP) | Community | local | JavaScript, MIT | `npx -y @wonderwhy-er/desktop-commander@latest` | A chat client with no terminal needs one, plus file search and diff edits | 10.7k |
| [Google Workspace MCP](https://github.com/taylorwilsdon/google_workspace_mcp) | Community | local | Python, MIT | `uvx workspace-mcp` | Gmail, Calendar, Drive, Docs and Sheets behind one OAuth 2.1 sign in | 3.7k |
| [Jupyter MCP Server](https://github.com/datalayer/jupyter-mcp-server) | Community | local | Python, BSD-3-Clause | `uvx jupyter-mcp-server@latest` | Running and editing cells in a live JupyterLab notebook | 1.4k |

### Reverse engineering

Connect an agent to a disassembler for malware triage, CTF work and binary analysis.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [IDA Pro MCP](https://github.com/mrexodia/ida-pro-mcp) | Community | local | Python, MIT | `ida-pro-mcp --install` | The same kind of workflow inside IDA Pro | 13.9k |
| [GhidraMCP](https://github.com/LaurieWired/GhidraMCP) | Community | local | Java, Apache-2.0 | `Ghidra plugin plus bridge_mcp_ghidra.py` | Decompiling, renaming functions and listing imports in Ghidra | 12.4k |

### Build and debug your own

Not servers you install for a task, but the frameworks and test tools you use to write one.

| Server | Maintained by | Runs | Stack | Start with | Reach for it when | Stars |
|---|---|---|---|---|---|---:|
| [FastMCP (Python)](https://github.com/PrefectHQ/fastmcp) | Community | local | Python, Apache-2.0 | `uv add fastmcp` | Writing a server in Python with a decorator per tool | 29.2k |
| [MCP Inspector](https://github.com/modelcontextprotocol/inspector) | MCP project | local | TypeScript, MIT | `npx @modelcontextprotocol/inspector` | Calling a server's tools by hand in a web UI, CLI or TUI before any model touches it | 11.6k |
| [mcp-use](https://github.com/mcp-use/mcp-use) | Community | local | TypeScript, MIT | `npx create-mcp-use-app` | A full stack framework for MCP servers and the apps that call them | 11.1k |
| [FastMCP (TypeScript)](https://github.com/punkpeye/fastmcp) | Community | local | TypeScript, MIT | `npm install fastmcp` | The same idea for TypeScript, with sessions and auth built in | 3.3k |

_52 entries. Stars, language and license come from the GitHub API, snapshot 30 December, heading into 2027. Entries inside a monorepo show the parent repo's stars and sort last in their table._
<!-- CATALOG:END -->

## Wiring a server into your client

Ready to copy configs are in [`configs/`](configs). The short version for the most common clients:

**Claude Code**

```bash
# local server over stdio
claude mcp add playwright -- npx @playwright/mcp@latest

# hosted server over HTTP
claude mcp add --transport http context7 https://mcp.context7.com/mcp

# share a server with your team by writing it to .mcp.json in the repo
claude mcp add --scope project chrome-devtools -- npx -y chrome-devtools-mcp@latest
```

**VS Code** reads `.vscode/mcp.json`, and the top level key is `servers`:

```json
{
  "servers": {
    "playwright": { "command": "npx", "args": ["@playwright/mcp@latest"] },
    "github": { "type": "http", "url": "https://api.githubcopilot.com/mcp/" }
  }
}
```

**Cursor** reads `~/.cursor/mcp.json` or `.cursor/mcp.json`, and **Claude Desktop** reads `claude_desktop_config.json`. Both use an `mcpServers` key. See [`configs/cursor-mcp.json`](configs/cursor-mcp.json) and [`configs/claude_desktop_config.json`](configs/claude_desktop_config.json).

## Before you connect anything

An MCP server is code that runs with your permissions and feeds text straight into a model that can act on it. Treat it like a new dependency with shell access.

1. **Read only first.** Supabase (`read_only=true`), MongoDB (`--readOnly`), Postgres MCP Pro (`--access-mode=restricted`), the MySQL server and the Kubernetes server (`read_only` in its config) all have a safe mode. Use it until the workflow has earned write access.
2. **Narrow the credentials.** Give the GitHub server a fine grained token for the repos it needs, not a classic token for everything. Same for cloud roles and database users.
3. **Scope the filesystem.** The Filesystem server only touches the folders you pass it. Pass one project folder, not your home directory.
4. **Fetched content is untrusted input.** A web page, an issue body or a README can contain instructions aimed at the model. The risk is highest when one session can read private data, read untrusted content and send data out at the same time, so avoid giving a single agent all three.
5. **Pin what you run.** `@latest` is convenient for trying a server. For a team config, pin a version so an upstream release does not change your tools overnight.
6. **Check what a hosted server asks for.** Read the OAuth consent screen before you approve it, and revoke access for servers you stopped using.
7. **Look before you trust.** Open the server in the [MCP Inspector](https://github.com/modelcontextprotocol/inspector) and read every tool name and description before a model sees them.

## Write your own in 30 lines

When nothing in the catalog fits, a small server is quick to write. [`examples/repo_stats_server.py`](examples/repo_stats_server.py) uses [FastMCP](https://github.com/PrefectHQ/fastmcp) to expose two read only tools over one project folder, and it refuses any path outside that folder.

```bash
# run it over stdio
uv run --with fastmcp examples/repo_stats_server.py /path/to/project

# poke at its tools in a browser before wiring it into a client
npx @modelcontextprotocol/inspector uv run --with fastmcp examples/repo_stats_server.py /path/to/project

# add it to Claude Code
claude mcp add repo-stats -- uv run --with fastmcp "$PWD/examples/repo_stats_server.py" "$PWD"
```

## Keeping the list honest

```bash
pip install pyyaml

# refresh stars, language, license and archive status from GitHub
GITHUB_TOKEN=ghp_your_token python scripts/refresh_metadata.py

# regenerate the catalog tables in this README
python render_table.py
```

`refresh_metadata.py` exits with an error when a listed repo has been archived or deleted. That is the cue to replace the entry. The [checks workflow](.github/workflows/checks.yml) fails any pull request where the README tables no longer match `servers.yaml`, and it checks that every link still resolves.

Missing a server that belongs here? Read [CONTRIBUTING.md](CONTRIBUTING.md) and open a pull request.

## License

The list and the code in this repo are released under the [MIT License](LICENSE). Every server listed keeps its own license, shown in the **Stack** column. Check it before you ship one inside a product.

Not affiliated with Anthropic, the MCP project or any vendor listed. Star counts are a snapshot, not a ranking of quality.

## Related repositories

- [cool-public-apis](https://github.com/KevTee72/cool-public-apis): Cool public APIs you can call right now, free and mostly keyless, each with a live example link and a script that checks they still work.
- [old-school-hacker-codes](https://github.com/KevTee72/old-school-hacker-codes): Old school hacker codes with sources: phreaking tones, modem AT commands, SysRq, Konami and Doom cheats, hexspeak, Jargon File.
- [static-residential-proxies](https://github.com/KevTee72/static-residential-proxies): Static residential proxies for developers: verify a fixed ISP IP, pin identities to IPs, cap connections, export inventory by API.
- [how-to-set-up-android-proxy-settings](https://github.com/KevTee72/how-to-set-up-android-proxy-settings): Android proxy settings for WiFi, APN, per app routing, emulator and ADB, with SOCKS5 setup, credential handling and fixes.
