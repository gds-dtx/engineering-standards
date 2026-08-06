#!/usr/bin/env python3
"""Generate adapter outputs for all supported AI coding tools.

Produces 3 distinct formats from the standards in modules/:
1. Canonical flat markdown (shared by Codex, Copilot, Cursor, Windsurf via symlinks)
2. Claude Code skills (YAML front matter with description/globs)
3. Kiro steering files (YAML front matter with inclusion/fileMatchPattern)

Usage:
    python scripts/build_adapters.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from standards_lib.query import query_standards

REPO_ROOT = Path(__file__).resolve().parent.parent
ADAPTERS_DIR = REPO_ROOT / "adapters"
CANONICAL_DIR = ADAPTERS_DIR / "canonical"
CLAUDE_CODE_DIR = ADAPTERS_DIR / "claude-code" / "skills"
KIRO_DIR = ADAPTERS_DIR / "kiro" / "steering"

MODULE_LABELS = {
    "core": "Always (all languages)",
    "python": "Python",
    "java": "Java / Spring Boot",
    "typescript": "TypeScript / React / Node",
}

MODULE_GLOBS = {
    "python": "**/*.py",
    "java": "**/*.java",
    "typescript": "**/*.{ts,tsx}",
}


def _get_actionable_standards(module_name: str) -> list[dict]:
    """Get MUST/SHOULD standards with automated or peer-review enforcement."""
    stds = query_standards(module=module_name)
    return [
        s for s in stds
        if s["conformance"] in ("MUST", "SHOULD")
        and any(e in s.get("enforcement", []) for e in ("automated", "peer-review"))
    ]


def _format_standards_block(standards: list[dict], heading: str) -> list[str]:
    """Format a list of standards as markdown bullet points under a heading."""
    lines = [f"## {heading}", ""]
    for s in standards:
        lines.append(f"- {s['title']} ({s['id']})")
    lines.append("")
    return lines


def build_canonical_full() -> str:
    """Generate the single canonical flat markdown with all standards."""
    lines = [
        "# UK Government Engineering Standards",
        "",
        "When writing code for UK Government digital services, follow these standards.",
        "Each rule traces to an authoritative framework (GDS Service Standard, NCSC, OWASP, WCAG, etc.).",
        "",
    ]

    for module_name, heading in MODULE_LABELS.items():
        actionable = _get_actionable_standards(module_name)
        if actionable:
            lines.extend(_format_standards_block(actionable, heading))

    lines.extend([
        "## Before finishing",
        "",
        "Ask yourself: would this code pass `python scripts/check_compliance.py`? If not, fix it now.",
        "",
        "## Source",
        "",
        "From the [UK Government Engineering Standards](https://github.com/gds-dtx/Engineering_standards) repository.",
        "",
    ])

    return "\n".join(lines)


def build_canonical_module(module_name: str) -> str | None:
    """Generate a language-specific canonical markdown subset."""
    actionable = _get_actionable_standards(module_name)
    if not actionable:
        return None

    heading = MODULE_LABELS.get(module_name, module_name.title())
    lines = [
        f"# UK Government Engineering Standards — {heading}",
        "",
        f"Standards that apply when writing {module_name} code for UK Government digital services.",
        "",
    ]
    lines.extend(_format_standards_block(actionable, heading))
    lines.extend([
        "## Source",
        "",
        "From the [UK Government Engineering Standards](https://github.com/gds-dtx/Engineering_standards) repository.",
        "",
    ])
    return "\n".join(lines)


def build_claude_code_skill() -> str:
    """Generate the Claude Code skill (same format as existing build_skill.py)."""
    lines = [
        "# UK Government Engineering Standards",
        "",
        "When writing code for UK Government digital services, proactively follow these standards without being asked. Don't wait for a compliance check to catch violations — write compliant code from the start.",
        "",
    ]

    for module_name, heading in MODULE_LABELS.items():
        actionable = _get_actionable_standards(module_name)
        if actionable:
            lines.extend(_format_standards_block(actionable, heading))

    lines.extend([
        "## Before finishing",
        "",
        "Ask yourself: would this code pass `python scripts/check_compliance.py`? If not, fix it now rather than letting CI catch it.",
        "",
        "## Source",
        "",
        "These standards are from the [UK Government Engineering Standards](https://github.com/gds-dtx/Engineering_standards) repository. Each rule traces back to an authoritative framework (GDS Service Standard, NCSC, OWASP, WCAG, etc.).",
        "",
    ])

    return "\n".join(lines)


def build_kiro_steering_full() -> str:
    """Generate Kiro steering file for core standards (inclusion: always)."""
    lines = [
        "---",
        "inclusion: always",
        "---",
        "",
        "# UK Government Engineering Standards",
        "",
        "When writing code for UK Government digital services, follow these standards.",
        "Each rule traces to an authoritative framework (GDS Service Standard, NCSC, OWASP, WCAG, etc.).",
        "",
    ]

    actionable = _get_actionable_standards("core")
    if actionable:
        lines.extend(_format_standards_block(actionable, "Core Standards"))

    lines.extend([
        "## Before finishing",
        "",
        "Ask yourself: would this code pass `python scripts/check_compliance.py`? If not, fix it now.",
        "",
    ])

    return "\n".join(lines)


def build_kiro_steering_module(module_name: str) -> str | None:
    """Generate Kiro steering file for a language module (conditional inclusion)."""
    actionable = _get_actionable_standards(module_name)
    if not actionable:
        return None

    glob_pattern = MODULE_GLOBS.get(module_name)
    if not glob_pattern:
        return None

    heading = MODULE_LABELS.get(module_name, module_name.title())
    lines = [
        "---",
        "inclusion: fileMatch",
        f'fileMatchPattern: "{glob_pattern}"',
        "---",
        "",
        f"# {heading} Standards",
        "",
        f"Standards that apply when writing {module_name} code for UK Government digital services.",
        "",
    ]
    lines.extend(_format_standards_block(actionable, heading))
    return "\n".join(lines)


def _write_if_changed(path: Path, content: str) -> bool:
    """Write file only if content differs. Returns True if written."""
    path.parent.mkdir(parents=True, exist_ok=True)
    current = path.read_text() if path.exists() else ""
    if content != current:
        path.write_text(content)
        return True
    return False


def main() -> None:
    updated = []

    # 1. Canonical flat markdown
    if _write_if_changed(CANONICAL_DIR / "standards-full.md", build_canonical_full()):
        updated.append("adapters/canonical/standards-full.md")

    for module_name in ("python", "java", "typescript"):
        content = build_canonical_module(module_name)
        if content:
            filename = f"standards-{module_name}.md"
            if _write_if_changed(CANONICAL_DIR / filename, content):
                updated.append(f"adapters/canonical/{filename}")

    # 2. Claude Code skill
    if _write_if_changed(CLAUDE_CODE_DIR / "uk-gov-standards.md", build_claude_code_skill()):
        updated.append("adapters/claude-code/skills/uk-gov-standards.md")

    # 3. Kiro steering files
    if _write_if_changed(KIRO_DIR / "engineering-standards.md", build_kiro_steering_full()):
        updated.append("adapters/kiro/steering/engineering-standards.md")

    for module_name in ("python", "java", "typescript"):
        content = build_kiro_steering_module(module_name)
        if content:
            filename = f"{module_name}-standards.md"
            if _write_if_changed(KIRO_DIR / filename, content):
                updated.append(f"adapters/kiro/steering/{filename}")

    if updated:
        print(f"✓ Updated {len(updated)} adapter files:")
        for f in updated:
            print(f"  {f}")
    else:
        print("All adapters are up to date.")


if __name__ == "__main__":
    main()
