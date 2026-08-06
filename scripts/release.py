#!/usr/bin/env python3
"""Create a new release of the engineering standards.

Usage:
    python scripts/release.py --version v1.0.0
    python scripts/release.py --version v1.1.0 --dry-run
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def run(cmd: list[str], check: bool = True, capture: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=REPO_ROOT, check=check, capture_output=capture, text=True)


def validate_version(version: str) -> None:
    if not re.match(r"^v\d+\.\d+\.\d+$", version):
        print(f"ERROR: Version must be in format vX.Y.Z, got '{version}'")
        sys.exit(1)


def check_clean_tree() -> None:
    result = run(["git", "status", "--porcelain"], capture=True)
    if result.stdout.strip():
        print("ERROR: Working tree is not clean. Commit or stash changes first.")
        print(result.stdout)
        sys.exit(1)


def check_tag_exists(version: str) -> bool:
    result = run(["git", "tag", "-l", version], capture=True)
    return version in result.stdout


def run_validation() -> None:
    print("Running validation...")
    result = run(["python3", "scripts/validate_standards.py"], check=False, capture=True)
    if result.returncode != 0:
        print("ERROR: Validation failed. Fix errors before releasing.")
        print(result.stdout)
        sys.exit(1)
    print(result.stdout.strip().split("\n")[-1])


def count_standards() -> dict[str, int]:
    import yaml
    modules_dir = REPO_ROOT / "modules"
    counts: dict[str, int] = {}
    total = 0
    for module_path in sorted(modules_dir.iterdir()):
        index_file = module_path / "standards-index.yaml"
        if not index_file.exists():
            continue
        with open(index_file) as f:
            data = yaml.safe_load(f)
        count = len(data.get("standards", []))
        counts[module_path.name] = count
        total += count
    counts["_total"] = total
    return counts


def create_tag(version: str, dry_run: bool) -> None:
    counts = count_standards()
    message = f"Release {version} — {counts['_total']} standards across {len(counts) - 1} modules"

    if dry_run:
        print(f"\n[DRY RUN] Would create tag: {version}")
        print(f"[DRY RUN] Message: {message}")
        return

    run(["git", "tag", "-a", version, "-m", message])
    print(f"\n✓ Created tag: {version}")
    print(f"  Message: {message}")


def push_tag(version: str, dry_run: bool) -> None:
    if dry_run:
        print(f"[DRY RUN] Would push tag {version} to origin")
        return

    run(["git", "push", "origin", version])
    print(f"✓ Pushed tag {version} to origin")


def create_release(version: str, dry_run: bool) -> None:
    counts = count_standards()
    notes = f"""## {version}

**{counts['_total']} standards** across {len(counts) - 1} modules.

| Module | Standards |
|--------|-----------|
"""
    for name, count in sorted(counts.items()):
        if name.startswith("_"):
            continue
        notes += f"| {name} | {count} |\n"

    notes += f"\nSee [CHANGELOG.md](CHANGELOG.md) for full details."

    if dry_run:
        print(f"[DRY RUN] Would create GitHub release {version}")
        print(notes)
        return

    # Build vsix
    vscode_dir = REPO_ROOT / "vscode-extension"
    print("Building VS Code extension...")
    run(["npm", "run", "compile"], check=True, capture=True)
    vsix_name = f"uk-gov-engineering-standards-{version.lstrip('v')}.vsix"
    run(["npx", "vsce", "package", "--out", vsix_name], check=True, capture=True)
    vsix_path = vscode_dir / vsix_name

    # Generate SBOM (Software Bill of Materials)
    print("Generating SBOM...")
    sbom_files = []
    bare = version.lstrip("v")

    # Python SBOM via cyclonedx-bom (full dependency tree)
    python_sbom = REPO_ROOT / f"sbom-python-{bare}.json"
    cdx_result = run(
        ["cyclonedx-py", "environment", "--output-format", "json",
         "--outfile", str(python_sbom)],
        check=False, capture=True
    )
    if cdx_result.returncode == 0 and python_sbom.exists():
        sbom_files.append(str(python_sbom))
        print(f"  ✓ Python SBOM (cyclonedx-bom): {python_sbom.name}")
    else:
        # Fallback to pip list if cyclonedx-bom not installed
        print("  ⚠ cyclonedx-bom not found, falling back to pip list")
        pip_result = run(["pip", "list", "--format=json"], check=False, capture=True)
        if pip_result.returncode == 0:
            import json as json_mod
            deps = json_mod.loads(pip_result.stdout)
            sbom = {
                "bomFormat": "CycloneDX",
                "specVersion": "1.5",
                "version": 1,
                "metadata": {
                    "component": {
                        "name": "uk-gov-engineering-standards",
                        "version": bare,
                        "type": "application",
                    }
                },
                "components": [
                    {"type": "library", "name": d["name"], "version": d["version"]}
                    for d in deps
                ],
            }
            python_sbom.write_text(json_mod.dumps(sbom, indent=2))
            sbom_files.append(str(python_sbom))
            print(f"  ✓ Python SBOM (pip list fallback): {python_sbom.name} ({len(deps)} packages)")

    # npm SBOM (full dependency tree)
    npm_sbom = REPO_ROOT / f"sbom-npm-{bare}.json"
    npm_result = run(
        ["npm", "sbom", "--sbom-format", "cyclonedx", "--omit", "dev"],
        check=False, capture=True
    )
    if npm_result.returncode == 0 and npm_result.stdout.strip():
        npm_sbom.write_text(npm_result.stdout)
        sbom_files.append(str(npm_sbom))
        print(f"  ✓ npm SBOM: {npm_sbom.name}")
    else:
        print("  ⚠ npm sbom not available (requires npm 9+)")

    # Create release
    cmd = [
        "gh", "release", "create", version,
        "--title", f"{version} — {counts['_total']} standards",
        "--notes", notes,
    ]
    if vsix_path.exists():
        cmd.append(str(vsix_path))
    for sbom_file in sbom_files:
        cmd.append(sbom_file)

    run(cmd)
    print(f"✓ Created GitHub release: {version}")


def update_references(version: str, dry_run: bool) -> None:
    """Run update_counts.py to update version references and counts, then commit."""
    if dry_run:
        print(f"[DRY RUN] Would update all @vX.Y.Z references to @{version}")
        print(f"[DRY RUN] Would commit and push the reference update")
        return

    print(f"\nUpdating version references to @{version}...")
    result = run(["python3", "scripts/update_counts.py"], check=False, capture=True)
    print(result.stdout.strip())

    # Check if anything changed
    status = run(["git", "status", "--porcelain"], capture=True)
    if status.stdout.strip():
        run(["git", "add", "-A"])
        run(["git", "commit", "-m", f"Update references to {version}"])
        run(["git", "push", "origin", "main"])
        print(f"✓ Version references updated and pushed")
    else:
        print("  (no changes needed)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a new standards release")
    parser.add_argument("--version", required=True, help="Version tag (e.g. v1.0.0)")
    parser.add_argument("--dry-run", action="store_true", help="Show what would happen without doing it")
    args = parser.parse_args()

    validate_version(args.version)

    if not args.dry_run:
        check_clean_tree()

    if check_tag_exists(args.version):
        print(f"ERROR: Tag {args.version} already exists")
        sys.exit(1)

    run_validation()

    print(f"\nCreating release {args.version}...")
    create_tag(args.version, args.dry_run)
    push_tag(args.version, args.dry_run)
    create_release(args.version, args.dry_run)
    update_references(args.version, args.dry_run)

    if not args.dry_run:
        print(f"\n{'='*50}")
        print(f"  Release {args.version} complete!")
        print(f"  https://github.com/gds-dtx/Engineering_standards/releases/tag/{args.version}")
        print(f"{'='*50}")

    print(f"\n⚠️  Before announcing: review these docs are still accurate:")
    print(f"  - README.md")
    print(f"  - CONTRIBUTING.md")
    print(f"  - modules/README.md")
    print(f"  - vscode-extension/README.md")
    print(f"  - docs/usage-by-role.md")
    print(f"  - docs/sources.md")
    print(f"  - docs/versioning.md")


if __name__ == "__main__":
    main()
