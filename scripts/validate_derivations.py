#!/usr/bin/env python3
"""Validate that derivation scores are consistent with conformance levels.

CI check: loads docs/_data/derivations.yaml, computes expected conformance from
factor scores and override rules, and compares against each standard's frontmatter.
"""

import re
import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DERIVATIONS_FILE = REPO_ROOT / "docs" / "_data" / "derivations.yaml"
MODULES_DIR = REPO_ROOT / "modules"

WEIGHTS = {
    "legal_obligation": 3,
    "source_tier": 2,
    "security_safety_impact": 2,
    "source_convergence": 1,
    "enforceability": 1,
}

REQUIRED_FACTORS = list(WEIGHTS.keys())


def compute_conformance(factors, override=None):
    total = sum(factors[k] * WEIGHTS[k] for k in WEIGHTS)

    # Override: legal mandate
    if factors.get("legal_obligation") == 2:
        return "MUST", total

    # Override: security floor
    if factors.get("security_safety_impact") == 2 and factors.get("source_tier", 0) >= 1:
        if total < 7:
            return "SHOULD", total
        # Otherwise normal scoring applies (it'll be SHOULD or MUST anyway)

    if total >= 12:
        return "MUST", total
    elif total >= 7:
        return "SHOULD", total
    else:
        return "COULD", total


def find_standard_file(standard_id):
    for filepath in MODULES_DIR.glob("*/standards/*.md"):
        if filepath.stem.upper() == standard_id.upper():
            return filepath
    return None


def get_frontmatter_conformance(filepath):
    content = filepath.read_text()
    match = re.search(r"^conformance:\s*(\w+)", content, re.MULTILINE)
    return match.group(1) if match else None


def main():
    if not DERIVATIONS_FILE.exists():
        print(f"ERROR: {DERIVATIONS_FILE} not found")
        sys.exit(1)

    with open(DERIVATIONS_FILE) as f:
        data = yaml.safe_load(f)

    derivations = data.get("derivations", [])
    if not derivations:
        print("ERROR: No derivations found in file")
        sys.exit(1)

    errors = []
    warnings = []

    for entry in derivations:
        sid = entry.get("id")
        if not sid:
            errors.append("Entry missing 'id' field")
            continue

        factors = entry.get("factors", {})
        override = entry.get("override")
        declared_conformance = entry.get("conformance")
        declared_total = entry.get("total")

        # Check all factors present
        for factor in REQUIRED_FACTORS:
            if factor not in factors:
                errors.append(f"{sid}: missing factor '{factor}'")
            elif factors[factor] not in (0, 1, 2):
                errors.append(f"{sid}: factor '{factor}' must be 0, 1, or 2 (got {factors[factor]})")

        if any(f not in factors for f in REQUIRED_FACTORS):
            continue

        # Compute expected
        expected_conformance, computed_total = compute_conformance(factors, override)

        # Check total matches
        if declared_total != computed_total:
            errors.append(
                f"{sid}: declared total {declared_total} != computed total {computed_total}"
            )

        # Check conformance matches (allowing documented elevations)
        if declared_conformance != expected_conformance:
            justification = entry.get("justification", "")
            if "Elevated" in justification or "elevated" in justification:
                warnings.append(
                    f"{sid}: declared {declared_conformance} (elevated from computed {expected_conformance})"
                )
            else:
                errors.append(
                    f"{sid}: declared conformance {declared_conformance} != "
                    f"computed {expected_conformance} (no elevation documented)"
                )

        # Cross-check against frontmatter
        filepath = find_standard_file(sid)
        if filepath:
            fm_conformance = get_frontmatter_conformance(filepath)
            if fm_conformance and fm_conformance != declared_conformance:
                errors.append(
                    f"{sid}: derivations.yaml says {declared_conformance} but "
                    f"frontmatter says {fm_conformance}"
                )
        else:
            warnings.append(f"{sid}: standard file not found in modules/")

    # Report
    if warnings:
        print(f"\n{'='*60}")
        print(f"WARNINGS ({len(warnings)}):")
        print(f"{'='*60}")
        for w in warnings:
            print(f"  ⚠  {w}")

    if errors:
        print(f"\n{'='*60}")
        print(f"ERRORS ({len(errors)}):")
        print(f"{'='*60}")
        for e in errors:
            print(f"  ✗  {e}")
        print(f"\n{len(errors)} error(s) found. Fix derivations.yaml or standard frontmatter.")
        sys.exit(1)

    print(f"\n✓ All {len(derivations)} derivations validated successfully.")
    if warnings:
        print(f"  ({len(warnings)} documented elevations noted)")
    sys.exit(0)


if __name__ == "__main__":
    main()
