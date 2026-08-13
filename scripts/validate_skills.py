from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("outbound-agent", "linkedin-monitor", "campaign-monitor")


def frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise ValueError("missing YAML frontmatter")
    values: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, separator, value = line.partition(":")
        if separator:
            values[key.strip()] = value.strip()
    return values


def validate() -> list[str]:
    errors: list[str] = []
    for name in SKILLS:
        skill_path = ROOT / name / "SKILL.md"
        metadata_path = ROOT / name / "agents" / "openai.yaml"
        if not skill_path.is_file():
            errors.append(f"{name}: missing SKILL.md")
            continue
        if not metadata_path.is_file():
            errors.append(f"{name}: missing agents/openai.yaml")
            continue
        skill = skill_path.read_text(encoding="utf-8")
        metadata = metadata_path.read_text(encoding="utf-8")
        try:
            fields = frontmatter(skill)
        except ValueError as exc:
            errors.append(f"{name}: {exc}")
            continue
        if fields.get("name") != name:
            errors.append(f"{name}: frontmatter name mismatch")
        if len(fields.get("description", "")) < 80:
            errors.append(f"{name}: description lacks trigger and boundary detail")
        if f"${name}" not in metadata:
            errors.append(f"{name}: default prompt does not invoke the skill")
        if "explicit approval" not in skill.lower() and "exact approval" not in skill.lower():
            errors.append(f"{name}: missing explicit approval boundary")
        if re.search(r"\[[A-Z][A-Z0-9_ -]{2,}\]", skill):
            errors.append(f"{name}: unresolved bracketed placeholder")
    return errors


if __name__ == "__main__":
    failures = validate()
    if failures:
        for failure in failures:
            print(f"FAIL {failure}")
        sys.exit(1)
    print(f"PASS validated {len(SKILLS)} installable skill packages")
