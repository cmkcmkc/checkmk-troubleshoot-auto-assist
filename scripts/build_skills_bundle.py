#!/usr/bin/env python3
"""Build dist/skills_bundle.json from .claude/skills for the n8n Jira triage workflow.

Usage:
  python scripts/build_skills_bundle.py          # (re)write the bundle
  python scripts/build_skills_bundle.py --check  # CI: fail if skills are invalid or the bundle is stale

The bundle is deterministic (no timestamps), so the same skills always give the same
file and the same content_hash. n8n prints that hash in every Jira comment it writes,
so you can trace each reply back to the exact skill content that produced it.
"""
import argparse
import hashlib
import json
import pathlib
import re
import sys

import yaml

REPO = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / ".claude" / "skills"
OUT = REPO / "dist" / "skills_bundle.json"

TEXT_EXT = {".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".cfg", ".conf",
            ".ini", ".mk", ".toml", ".xml", ".html"}
SCRIPT_EXT = {".py", ".sh", ".bash", ".js", ".ts", ".ps1"}  # an LLM on Vertex cannot run these
MAX_FILE_BYTES = 150_000
MAX_DESCRIPTION = 1024
FRONTMATTER = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.S)


def load_skill(skill_md: pathlib.Path) -> dict:
    skill_dir = skill_md.parent
    raw = skill_md.read_text(encoding="utf-8")
    match = FRONTMATTER.match(raw)
    if not match:
        raise ValueError(f"{skill_md}: missing YAML frontmatter (--- name/description ---)")
    meta = yaml.safe_load(match.group(1)) or {}
    name = str(meta.get("name") or "").strip()
    description = " ".join(str(meta.get("description") or "").split())
    if not name:
        raise ValueError(f"{skill_md}: frontmatter has no 'name'")
    if not description:
        raise ValueError(f"{skill_md}: frontmatter has no 'description' (the router needs it)")
    if len(description) > MAX_DESCRIPTION:
        raise ValueError(f"{skill_md}: description longer than {MAX_DESCRIPTION} chars")

    files, scripts, skipped = {}, [], []
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file() or path == skill_md:
            continue
        rel = path.relative_to(skill_dir).as_posix()
        suffix = path.suffix.lower()
        if suffix in SCRIPT_EXT:
            scripts.append(rel)
        elif suffix not in TEXT_EXT or path.stat().st_size > MAX_FILE_BYTES:
            skipped.append(rel)
        else:
            files[rel] = path.read_text(encoding="utf-8", errors="replace")

    return {
        "name": name,
        "description": description,
        "path": skill_dir.relative_to(SKILLS_DIR).as_posix(),
        "skill_md": match.group(2).strip(),
        "files": files,
        "scripts_not_loaded": scripts,
        "skipped_files": skipped,
    }


def build() -> str:
    skills, errors = [], []
    for skill_md in sorted(SKILLS_DIR.rglob("SKILL.md")):
        try:
            skills.append(load_skill(skill_md))
        except Exception as exc:  # collect all problems, report at once
            errors.append(str(exc))

    names = [s["name"] for s in skills]
    dupes = sorted({n for n in names if names.count(n) > 1})
    if dupes:
        errors.append(f"duplicate skill names: {', '.join(dupes)}")
    if not skills:
        errors.append(f"no SKILL.md found under {SKILLS_DIR}")
    if errors:
        print("Skill validation failed:\n  - " + "\n  - ".join(errors), file=sys.stderr)
        sys.exit(1)

    canonical = json.dumps(skills, sort_keys=True, ensure_ascii=False)
    bundle = {
        "format_version": 1,
        "content_hash": hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:12],
        "skill_count": len(skills),
        "skills": skills,
    }
    for s in skills:
        if s["scripts_not_loaded"]:
            print(f"note: {s['name']}: scripts not usable by the LLM: {', '.join(s['scripts_not_loaded'])}")
    return json.dumps(bundle, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if the committed bundle is stale")
    args = parser.parse_args()

    text = build()
    if args.check:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != text:
            print(f"{OUT.relative_to(REPO)} is stale. Run: python scripts/build_skills_bundle.py",
                  file=sys.stderr)
            sys.exit(1)
        print("skills bundle is up to date")
        return

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    bundle = json.loads(text)
    print(f"wrote {OUT.relative_to(REPO)}: {bundle['skill_count']} skills, hash {bundle['content_hash']}")


if __name__ == "__main__":
    main()
