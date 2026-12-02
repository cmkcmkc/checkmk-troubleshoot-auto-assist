#!/usr/bin/env python3
"""Sync the shared reply rules into every skill, then build the distribution files.

Usage:
  python scripts/build_skills_bundle.py          # sync the skills and (re)write dist/
  python scripts/build_skills_bundle.py --check  # CI: fail if a skill is invalid, a copy of
                                                 # the reply rules drifted, or dist/ is stale

The reply rules live once, between the consultant-core markers in
.claude/skills/cmk-consultant-reply/SKILL.md. This script copies that block to the top of
every other SKILL.md, so each skill folder works on its own: n8n's router loads only the
skills it picks, and other tools may import a single folder.

Outputs (deterministic, no timestamps, so the same skills always give the same files):
  dist/skills_bundle.json  read by n8n; it records the content_hash on each issue it answers
  dist/skills_all.md       all skills in one Markdown file, to upload as a knowledge file
                           to ChatGPT, Gemini, Claude Projects or any other assistant
  dist/system_prompt.md    the reply rules as a system prompt / custom instructions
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
DIST = REPO / "dist"
BUNDLE = DIST / "skills_bundle.json"
ALL_MD = DIST / "skills_all.md"
SYSTEM_PROMPT = DIST / "system_prompt.md"

TEXT_EXT = {".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".cfg", ".conf",
            ".ini", ".mk", ".toml", ".xml", ".html"}
SCRIPT_EXT = {".py", ".sh", ".bash", ".js", ".ts", ".ps1"}  # an LLM on Vertex cannot run these
MAX_FILE_BYTES = 150_000
MAX_DESCRIPTION = 1024
INSTRUCTIONS_SOFT_LIMIT = 8000  # custom-instruction fields (e.g. custom GPTs) cap around here
FRONTMATTER = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.S)

SHARED_SOURCE = SKILLS_DIR / "cmk-consultant-reply" / "SKILL.md"
SHARED_BLOCK = re.compile(r"<!-- BEGIN consultant-core[^\n]*-->\n(.*?)<!-- END consultant-core -->\n", re.S)
COPY_BEGIN = "<!-- BEGIN consultant-core: copied from cmk-consultant-reply/SKILL.md, edit it there -->"
COPY_END = "<!-- END consultant-core -->"
# Closes the copied block in every other skill, so the skill's own content gets a heading.
COPY_TRAILER = ("\n## Skill-specific guidance\n\n"
                "The guidance below adds detail for this topic. It may refine what to request,\n"
                "but it never relaxes the acknowledgement, the evidence rules or the style above.\n")
H1 = re.compile(r"^# .*\n", re.M)


def rel(path: pathlib.Path) -> str:
    return path.relative_to(REPO).as_posix()


# ---------------------------------------------------------------- shared reply rules

def shared_rules() -> str:
    match = SHARED_BLOCK.search(SHARED_SOURCE.read_text(encoding="utf-8"))
    if not match:
        sys.exit(f"{rel(SHARED_SOURCE)}: consultant-core markers not found")
    return match.group(1)


def with_shared_rules(text: str, rules: str, path: pathlib.Path) -> str:
    """Return text with the shared block replaced, or inserted under the first '# ' title."""
    wrapped = f"{COPY_BEGIN}\n{rules}{COPY_TRAILER}{COPY_END}\n"
    if SHARED_BLOCK.search(text):
        return SHARED_BLOCK.sub(lambda _: wrapped, text, count=1)
    frontmatter = FRONTMATTER.match(text)
    title = H1.search(text, frontmatter.start(2) if frontmatter else 0)
    if not title:
        raise ValueError(f"{rel(path)}: no '# ' title line to put the reply rules under")
    return text[:title.end()] + "\n" + wrapped + text[title.end():]


def sync_shared_rules(check: bool) -> list:
    """Copy the reply rules into every other SKILL.md. Returns the files that were stale."""
    rules = shared_rules()
    stale = []
    for skill_md in sorted(SKILLS_DIR.rglob("SKILL.md")):
        if skill_md == SHARED_SOURCE:
            continue
        current = skill_md.read_text(encoding="utf-8")
        wanted = with_shared_rules(current, rules, skill_md)
        if wanted != current:
            stale.append(rel(skill_md))
            if not check:
                skill_md.write_text(wanted, encoding="utf-8")
    return stale


# ---------------------------------------------------------------- skills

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
        rel_path = path.relative_to(skill_dir).as_posix()
        suffix = path.suffix.lower()
        if suffix in SCRIPT_EXT:
            scripts.append(rel_path)
        elif suffix not in TEXT_EXT or path.stat().st_size > MAX_FILE_BYTES:
            skipped.append(rel_path)
        else:
            files[rel_path] = path.read_text(encoding="utf-8", errors="replace")

    return {
        "name": name,
        "description": description,
        "path": skill_dir.relative_to(SKILLS_DIR).as_posix(),
        "skill_md": match.group(2).strip(),
        "files": files,
        "scripts_not_loaded": scripts,
        "skipped_files": skipped,
    }


def load_skills() -> list:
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
    return skills


# ---------------------------------------------------------------- outputs

def render_bundle(skills: list) -> tuple:
    canonical = json.dumps(skills, sort_keys=True, ensure_ascii=False)
    content_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:12]
    bundle = {
        "format_version": 1,
        "content_hash": content_hash,
        "skill_count": len(skills),
        "skills": skills,
    }
    return json.dumps(bundle, indent=1, sort_keys=True, ensure_ascii=False) + "\n", content_hash


def render_system_prompt(rules: str) -> str:
    return (
        "You are a Checkmk consultant in a direct conversation with a Checkmk customer. Every "
        "reply you write goes straight to the customer, exactly as written.\n\n"
        "Your Checkmk knowledge comes as skills: playbooks per problem area with the exact "
        "commands, paths, policies and reference indexes to use. You may receive them as skill "
        "folders, as the file skills_all.md, or inside the prompt. For each ticket, use the "
        "skills whose description matches it and follow their instructions. The reply rules "
        "below apply to every reply and take precedence.\n\n"
        + rules
    )


def fenced(rel_path: str, content: str) -> str:
    if rel_path.endswith(".md"):
        return content.strip() + "\n"
    lang = pathlib.PurePosixPath(rel_path).suffix.lstrip(".") or "text"
    return f"```{lang}\n{content.rstrip()}\n```\n"


def render_all_md(skills: list, rules: str, content_hash: str) -> str:
    out = [
        "# Checkmk consultant skills\n",
        f"All skills from .claude/skills in one file (content hash {content_hash}). Generated by "
        "scripts/build_skills_bundle.py; do not edit by hand.\n",
        "How to use this file: follow the reply rules below in every reply. Then find the "
        "skills in the index whose description matches the ticket, and follow those sections. "
        "A skill's reference files follow directly after it.\n",
        rules,
        "## Skill index\n",
        "".join(f"- {s['name']}: {s['description']}\n" for s in skills),
    ]
    for s in skills:
        body = re.sub(r"\n{3,}", "\n\n", SHARED_BLOCK.sub("", s["skill_md"])).strip()
        out.append(f"---\n\n## Skill: {s['name']}\n\nUse when: {s['description']}\n\n{body}\n")
        for rel_path, content in s["files"].items():
            out.append(f"### File: {s['path']}/{rel_path}\n\n{fenced(rel_path, content)}")
        if s["skipped_files"]:
            out.append("Not included here (too large or not text): "
                       + ", ".join(f"{s['path']}/{p}" for p in s["skipped_files"]) + "\n")
    return "\n".join(out)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true",
                        help="fail if the reply rules drifted or dist/ is stale")
    args = parser.parse_args()

    stale_skills = sync_shared_rules(check=args.check)
    if args.check and stale_skills:
        print("The shared reply rules are out of sync in:\n  - " + "\n  - ".join(stale_skills)
              + "\nEdit them only in cmk-consultant-reply/SKILL.md, then run: "
                "python scripts/build_skills_bundle.py", file=sys.stderr)
        sys.exit(1)
    for path in stale_skills:
        print(f"synced reply rules into {path}")

    skills = load_skills()
    rules = shared_rules()
    bundle_text, content_hash = render_bundle(skills)
    outputs = {
        BUNDLE: bundle_text,
        ALL_MD: render_all_md(skills, rules, content_hash),
        SYSTEM_PROMPT: render_system_prompt(rules),
    }
    for s in skills:
        if s["scripts_not_loaded"]:
            print(f"note: {s['name']}: scripts not usable by the LLM: {', '.join(s['scripts_not_loaded'])}")
    if len(outputs[SYSTEM_PROMPT]) > INSTRUCTIONS_SOFT_LIMIT:
        print(f"note: {rel(SYSTEM_PROMPT)} is {len(outputs[SYSTEM_PROMPT])} chars; some assistants "
              f"cap custom instructions at about {INSTRUCTIONS_SOFT_LIMIT}")

    if args.check:
        stale = [rel(p) for p, text in outputs.items()
                 if not p.exists() or p.read_text(encoding="utf-8") != text]
        if stale:
            print(f"stale: {', '.join(stale)}. Run: python scripts/build_skills_bundle.py",
                  file=sys.stderr)
            sys.exit(1)
        print("skills are in sync and dist/ is up to date")
        return

    DIST.mkdir(parents=True, exist_ok=True)
    for path, text in outputs.items():
        path.write_text(text, encoding="utf-8")
    print(f"wrote dist/: {len(skills)} skills, hash {content_hash}, "
          f"system prompt {len(outputs[SYSTEM_PROMPT])} chars")


if __name__ == "__main__":
    main()
