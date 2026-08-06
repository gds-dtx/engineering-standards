# Claude Code Adapter

Claude Code automatically reads `.claude/skills/` from the project root. The symlink at `.claude/skills/` points here.

## Setup

No setup needed — clone the repo and open it in Claude Code. Standards are applied automatically.

## Skills included

- `uk-gov-standards.md` — generated from `modules/` (run `python3 scripts/build_adapters.py` to update)
- `new-standard.md` — scaffold a new standard
- `rebuild-graph.md` — regenerate the sources graph
- `preflight.md` — validate + build check before pushing
- `impact.md` — show what's affected by a change
- `add-source.md` — add a new source framework

## Tier 2: MCP server

For active tooling (query, compliance checks), configure the MCP server in Claude Code settings:

```json
{
  "mcpServers": {
    "engineering-standards": {
      "command": "python3",
      "args": ["mcp-server/server.py"]
    }
  }
}
```
