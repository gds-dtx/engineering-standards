# Adapters — Multi-Provider AI Tool Support

This directory contains generated outputs that surface engineering standards to AI coding tools. The architecture minimises duplication:

## How it works

```
modules/*/standards/*.md          ← Source of truth (hand-authored)
        │
        ▼
scripts/build_adapters.py         ← Generates 3 formats
        │
        ├── adapters/canonical/   ← Flat markdown (shared by 5 providers via symlinks)
        ├── adapters/claude-code/ ← Claude Code skills format (YAML front matter)
        └── adapters/kiro/        ← Kiro steering format (inclusion modes)
```

## Supported providers

| Provider | Config path | Format | How it's wired |
|----------|-------------|--------|----------------|
| **Codex** | `AGENTS.md` | Flat markdown | Symlink → `canonical/standards-full.md` |
| **GitHub Copilot** | `.github/copilot-instructions.md` | Flat markdown | Symlink → `canonical/standards-full.md` |
| **Cursor** | `.cursorrules` | Flat markdown | Symlink → `canonical/standards-full.md` |
| **Windsurf** | `.windsurfrules` | Flat markdown | Symlink → `canonical/standards-full.md` |
| **Claude Code** | `.claude/skills/` | Skill files | Symlink → `claude-code/skills/` |
| **Kiro** | `.kiro/steering/` | Steering files | Symlink → `kiro/steering/` |
| **Any LLM** | `canonical/standards-full.md` | Flat markdown | Copy into your system prompt |

## Updating

After adding or changing standards in `modules/`:

```bash
python3 scripts/build_adapters.py
```

This regenerates all 3 formats. Symlinks propagate changes to all 7 providers automatically.

## Adding a new provider

If the new tool reads flat markdown (like Codex/Copilot/Cursor/Windsurf), just add a symlink to `canonical/standards-full.md`. No new format needed.

If the tool needs a genuinely different format (like Kiro's `inclusion` front matter), add a new generator function in `build_adapters.py`.
