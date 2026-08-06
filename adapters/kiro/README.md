# Kiro Adapter

Kiro (AWS AI IDE) reads `.kiro/steering/` from the project root. The symlink at `.kiro/steering/` points here.

## Setup

No setup needed — clone the repo and open it in Kiro. Standards are applied automatically via steering files.

## How it works

Kiro steering files use YAML front matter to control when they load:

- `engineering-standards.md` — `inclusion: always` — core standards in every interaction
- `python-standards.md` — `inclusion: fileMatch` with `**/*.py` — loaded only when editing Python
- `java-standards.md` — `inclusion: fileMatch` with `**/*.java` — loaded only when editing Java
- `typescript-standards.md` — `inclusion: fileMatch` with `**/*.{ts,tsx}` — loaded only when editing TypeScript

This means developers only see the standards relevant to the language they're currently working in.

## Updating

```bash
python3 scripts/build_adapters.py
```

## Tier 2: MCP integration

Kiro supports MCP servers. For active querying and compliance checks, add to your Kiro MCP config:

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
