#!/usr/bin/env python3
"""Validate SKILL.md packs: frontmatter, names, references and links."""
import re
import sys
import pathlib

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []
warnings = []
seen_names = {}

FENCE = re.compile(r"```.*?```", re.S)
INLINE = re.compile(r"`[^`]*`")
LINK = re.compile(r"\]\(([^)]+)\)")
REF = re.compile(r"(?:\./)?references/([^()\s\]]+?\.md)")


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append(f"{path}: missing YAML frontmatter")
        return None, text
    try:
        data = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as exc:
        errors.append(f"{path}: invalid YAML: {exc}")
        return None, text
    if not isinstance(data, dict):
        errors.append(f"{path}: frontmatter is not a mapping")
        return None, text
    return data, text


def check_pack(path, require_dir_match=False):
    rel = path.relative_to(ROOT)
    data, text = frontmatter(path)
    if data is None:
        return

    name = data.get("name")
    if not name:
        errors.append(f"{rel}: missing name")
    else:
        if name in seen_names:
            errors.append(f"{rel}: duplicate name '{name}' (also {seen_names[name]})")
        seen_names[name] = rel
        if require_dir_match and name != path.parent.name:
            errors.append(f"{rel}: name '{name}' != directory '{path.parent.name}'")

    if not data.get("description"):
        errors.append(f"{rel}: missing description")

    pack_dir = path.parent
    refs_dir = pack_dir / "references"
    referenced = set()
    for target in REF.findall(text):
        referenced.add(target.rstrip("/"))
    actual = set()
    if refs_dir.is_dir():
        actual = {
            str(p.relative_to(refs_dir)).replace("\\", "/")
            for p in refs_dir.rglob("*.md")
        }

    for missing in sorted(referenced - actual):
        errors.append(f"{rel}: indexed reference not found: references/{missing}")
    for orphan in sorted(actual - referenced):
        errors.append(f"{rel}: reference not indexed in SKILL.md: references/{orphan}")

    prose = INLINE.sub("", FENCE.sub("", text))
    for link in LINK.findall(prose):
        link = link.strip()
        if link.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = link.split("#", 1)[0].strip()
        if not target:
            continue
        resolved = (pack_dir / target).resolve()
        if not resolved.exists():
            warnings.append(f"{rel}: broken relative link: {link}")


for skill in sorted((ROOT / "senior").glob("*/SKILL.md")):
    check_pack(skill, require_dir_match=True)

for base in ("web-fullstack", "content"):
    base_dir = ROOT / base
    if base_dir.is_dir():
        for skill in sorted(base_dir.rglob("SKILL.md")):
            check_pack(skill)

for line in warnings:
    print(f"  WARN: {line}")

if errors:
    print()
    for line in errors:
        print(f"  ERROR: {line}")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1)

print(f"skills OK ({len(seen_names)} packs, {len(warnings)} warning(s))")
