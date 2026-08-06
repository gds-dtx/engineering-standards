#!/usr/bin/env python3
"""Detect potential overlapping standards across modules.

Advisory tool (not blocking CI). Analyses tags, categories, and titles to surface
standards that may cover the same ground. Reports whether relates_to already links them.
"""

import re
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
MODULES_DIR = REPO_ROOT / "modules"

SIMILARITY_THRESHOLD = 0.4


def load_all_standards():
    standards = []
    seen_ids = set()
    for filepath in sorted(MODULES_DIR.glob("*/standards/*.md")):
        content = filepath.read_text()
        # Extract frontmatter
        match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
        if not match:
            continue
        try:
            fm = yaml.safe_load(match.group(1))
        except yaml.YAMLError:
            continue

        sid = fm.get("id", "")
        if sid in seen_ids:
            continue
        seen_ids.add(sid)

        standards.append({
            "id": sid,
            "title": fm.get("title", ""),
            "category": fm.get("category", ""),
            "tags": set(fm.get("tags", [])),
            "platform": fm.get("applies_to", {}).get("platform", "any"),
            "module": filepath.parent.parent.name,
            "relates_to": fm.get("relates_to", []),
            "conformance": fm.get("conformance", ""),
        })
    return standards


def jaccard(set_a, set_b):
    if not set_a and not set_b:
        return 0.0
    intersection = set_a & set_b
    union = set_a | set_b
    return len(intersection) / len(union)


def title_overlap(title_a, title_b):
    words_a = set(title_a.lower().split())
    words_b = set(title_b.lower().split())
    # Remove common stop words
    stop = {"the", "a", "an", "in", "on", "for", "and", "or", "not", "with", "must", "should", "could"}
    words_a -= stop
    words_b -= stop
    if not words_a or not words_b:
        return 0.0
    return jaccard(words_a, words_b)


def detect_overlaps(standards):
    overlaps = []
    n = len(standards)

    for i in range(n):
        for j in range(i + 1, n):
            a = standards[i]
            b = standards[j]

            # Skip same-module pairs (internal overlap is expected)
            if a["module"] == b["module"]:
                continue

            # Calculate similarity
            tag_sim = jaccard(a["tags"], b["tags"])
            title_sim = title_overlap(a["title"], b["title"])

            # Combined score (tags weighted more)
            combined = (tag_sim * 0.6) + (title_sim * 0.4)

            if combined >= SIMILARITY_THRESHOLD:
                # Check if already linked
                linked = (
                    b["id"] in (a.get("relates_to") or []) or
                    a["id"] in (b.get("relates_to") or [])
                )
                overlaps.append({
                    "a": a["id"],
                    "b": b["id"],
                    "tag_similarity": round(tag_sim, 2),
                    "title_similarity": round(title_sim, 2),
                    "combined": round(combined, 2),
                    "linked": linked,
                    "a_title": a["title"],
                    "b_title": b["title"],
                })

    return sorted(overlaps, key=lambda x: -x["combined"])


def main():
    standards = load_all_standards()
    print(f"Loaded {len(standards)} standards from {len(set(s['module'] for s in standards))} modules\n")

    overlaps = detect_overlaps(standards)

    if not overlaps:
        print("No cross-module overlaps detected above threshold.")
        return

    resolved = [o for o in overlaps if o["linked"]]
    unresolved = [o for o in overlaps if not o["linked"]]

    if unresolved:
        print(f"{'='*70}")
        print(f"UNRESOLVED OVERLAPS ({len(unresolved)}) — consider adding relates_to")
        print(f"{'='*70}\n")
        for o in unresolved:
            print(f"  {o['a']} <-> {o['b']}  (similarity: {o['combined']})")
            print(f"    {o['a']}: {o['a_title']}")
            print(f"    {o['b']}: {o['b_title']}")
            print()

    if resolved:
        print(f"{'='*70}")
        print(f"RESOLVED OVERLAPS ({len(resolved)}) — already linked via relates_to")
        print(f"{'='*70}\n")
        for o in resolved:
            print(f"  ✓ {o['a']} <-> {o['b']}  (similarity: {o['combined']})")
            print(f"    {o['a']}: {o['a_title']}")
            print(f"    {o['b']}: {o['b_title']}")
            print()

    print(f"\nSummary: {len(resolved)} resolved, {len(unresolved)} unresolved")


if __name__ == "__main__":
    main()
