#!/usr/bin/env python3
"""Sync the shared reply rules into every skill, then build everything in dist/.

Usage:
  python3 scripts/build_skills_bundle.py          # sync the skills and (re)write dist/
  python3 scripts/build_skills_bundle.py --check  # CI: fail if a skill or package.yml is
                                                  # invalid, a copy of the reply rules drifted,
                                                  # or dist/ is stale

Sources (edit these):
  .claude/skills/<skill>/  the skills. The reply rules live once, between the consultant-core
                           markers in cmk-consultant-reply/SKILL.md; this script copies that
                           block into every other SKILL.md, so each folder also works alone.
  package.yml              name and description of the chat skill, always_skills, chat_note,
                           chat_intake
  chat/INTAKE.md           what the model asks for in a chat before troubleshooting (chat only)

Outputs (deterministic: the same sources always give the same files):
  dist/skills_bundle.json  for automations: every skill, always_skills, the reply rules and
                           the content_hash
  dist/<name>/             the chat skill: SKILL.md, plus topics/<skill>/TOPIC.md and the
                           skill's reference files for every skill
  dist/<name>.zip          that folder as a zip, to upload to Claude, ChatGPT or Gemini
  dist/<name>.md           the same skill as one Markdown file, for any other LLM
  dist/system_prompt.md    the reply rules, for an instructions field (about 8,000 characters)
"""
import argparse
import hashlib
import io
import json
import pathlib
import re
import shutil
import sys
import zipfile

import yaml

REPO = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / ".claude" / "skills"
PACKAGE_YML = REPO / "package.yml"
DIST = REPO / "dist"
BUNDLE = DIST / "skills_bundle.json"
SYSTEM_PROMPT = DIST / "system_prompt.md"
BUNDLE_FORMAT = 2  # 2: adds always_skills and reply_rules

TEXT_EXT = {".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".cfg", ".conf",
            ".ini", ".mk", ".toml", ".xml", ".html"}
SCRIPT_EXT = {".py", ".sh", ".bash", ".js", ".ts", ".ps1"}  # an LLM without a shell cannot run these
MAX_FILE_BYTES = 150_000
MAX_DESCRIPTION = 1024
INSTRUCTIONS_SOFT_LIMIT = 8000  # custom-instruction fields (e.g. custom GPTs) cap around here

# The chat skill must import into every app that reads Agent Skills (Claude, ChatGPT, Gemini)
PACKAGE_EXT = {".md", ".txt", ".json"}  # plain-text types that Gemini lists as supported
MAX_PACKAGE_FILES = 100                 # Gemini: more files fail the upload
MAX_PACKAGE_BYTES = 100 * 1024 * 1024   # Gemini: a larger skill fails the upload
SKILL_MD_SOFT_LIMIT = 20_000            # about 5,000 tokens, the most Anthropic recommends
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ZIP_DATE = (1980, 1, 1, 0, 0, 0)        # fixed, so the same files always give the same zip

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

# Text of the chat skill. Part of the content hash, so a change here gives a new version.
TITLE = "# Checkmk troubleshoot-auto-assist"
VERSION_LINE = ("Version {hash} (content hash). Generated from {homepage}; edit the skills "
                "there, not this file.")
SINGLE_FILE_INTRO = ("This is the whole {name} skill in one file, for apps that cannot import a "
                     "skill. Its instructions come first. Every file of the skill follows under "
                     "a heading \"File: <path>\"; where the instructions say to read a file, "
                     "read the section with that path.")
HOW_TO = """## How to use this skill

1. Before your first reply in a conversation, read these files in full. They apply to every
   request:
   - {intake} (the facts to ask for in a chat before you troubleshoot)
{always}
2. In the topic list at the end, pick the topics whose "Use when" matches the request and
   read their TOPIC.md. Read a topic's other files when its text points to them.
3. Write every reply by the reply rules below. A topic adds detail; it never relaxes them.

Topic cmk-x is the file topics/cmk-x/TOPIC.md, and "see cmk-x" in a topic means that file. A
path inside a topic file, such as references/catalog.md, is relative to that topic's folder.
"""
ALWAYS_LINE = "   - {path} ({title})"
ALWAYS_FILES = "; its other files, read when it points to them: {files}"
NOT_INCLUDED = ("These files are not part of this skill (too large, or not plain text); work "
                "without them: {files}.")
TOPICS_HEADING = "## Topics"
TOPIC_ENTRY = "- {name}: {path}\n  Use when: {description}"
TOPIC_FILES = "\n  Files: {files}"
TOPIC_HEADER = "Topic {name}. Use when: {description}"
SYSTEM_PROMPT_LINE = ("Your Checkmk knowledge is the skill {name}, as skill files or as the "
                      "single file {name}.md: follow its instructions and read the topics that "
                      "match the request. The reply rules below apply to every reply and take "
                      "precedence.")
TEMPLATES = [TITLE, VERSION_LINE, SINGLE_FILE_INTRO, HOW_TO, ALWAYS_LINE, ALWAYS_FILES,
             NOT_INCLUDED, TOPICS_HEADING, TOPIC_ENTRY, TOPIC_FILES, TOPIC_HEADER,
             SYSTEM_PROMPT_LINE]


def rel(path: pathlib.Path) -> str:
    return path.relative_to(REPO).as_posix()


def fail(title: str, errors: list) -> None:
    print(title + "\n  - " + "\n  - ".join(errors), file=sys.stderr)
    sys.exit(1)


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
        fail("Skill validation failed:", errors)
    return skills


def load_package(skills: list) -> dict:
    """Read and check package.yml: the chat skill's name and description, always_skills, chat_note
    and chat_intake (a Markdown file that goes only into the chat skill, as INTAKE.md)."""
    if not PACKAGE_YML.exists():
        sys.exit(f"{rel(PACKAGE_YML)} is missing")
    raw = yaml.safe_load(PACKAGE_YML.read_text(encoding="utf-8")) or {}
    flat = lambda key: " ".join(str(raw.get(key) or "").split())
    pkg = {"name": flat("name"), "description": flat("description"), "homepage": flat("homepage"),
           "always_skills": raw.get("always_skills") or [], "chat_note": flat("chat_note")}
    errors = []
    intake = REPO / flat("chat_intake") if flat("chat_intake") else None
    if not intake or intake.suffix != ".md" or not intake.is_file():
        errors.append("chat_intake: the path of an existing .md file, such as chat/INTAKE.md")
    else:
        pkg["chat_intake"] = intake.read_text(encoding="utf-8")
    name, description = pkg["name"], pkg["description"]
    # Claude, ChatGPT and Gemini accept a skill name like this; Claude rejects these two words
    if not NAME_RE.match(name) or len(name) > 64 or "claude" in name or "anthropic" in name:
        errors.append("name: lowercase letters, digits and single hyphens, at most 64 "
                      "characters, without 'claude' or 'anthropic'")
    if not description or len(description) > MAX_DESCRIPTION:
        errors.append(f"description: required, at most {MAX_DESCRIPTION} characters")
    # It goes into the frontmatter as plain YAML, which every app's parser reads
    for bad in ("<", ">", ": ", " #"):
        if bad in description:
            errors.append(f"description: must not contain {bad!r}")
    if description[:1] in set("!&*[]{}|>'\"%@`,?:-#"):
        errors.append("description: must not start with a YAML special character")
    if not pkg["homepage"].startswith("https://"):
        errors.append("homepage: the https:// address of the repository")
    always = pkg["always_skills"]
    if not isinstance(always, list) or not all(isinstance(a, str) for a in always):
        errors.append("always_skills: a list of skill names")
    else:
        known = {s["name"] for s in skills}
        unknown = [a for a in always if a not in known]
        if unknown:
            errors.append(f"always_skills: no such skill: {', '.join(unknown)}")
        if len(set(always)) != len(always):
            errors.append("always_skills: a name is listed twice")
    if not pkg["chat_note"]:
        errors.append("chat_note: required")
    if errors:
        fail(f"{rel(PACKAGE_YML)} is invalid:", errors)
    return pkg


def content_hash(skills: list, pkg: dict) -> str:
    canonical = json.dumps({"skills": skills, "package": pkg, "templates": TEMPLATES},
                           sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:12]


# ---------------------------------------------------------------- outputs

def render_bundle(skills: list, pkg: dict, rules: str, chash: str) -> str:
    bundle = {
        "format_version": BUNDLE_FORMAT,
        "content_hash": chash,
        "skill_count": len(skills),
        "always_skills": pkg["always_skills"],
        "reply_rules": rules.strip() + "\n",
        "skills": skills,
    }
    return json.dumps(bundle, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def render_system_prompt(rules: str, pkg: dict) -> str:
    return (pkg["chat_note"] + "\n\n" + SYSTEM_PROMPT_LINE.format(name=pkg["name"]) + "\n\n"
            + rules)


def topic_body(skill: dict) -> str:
    """A skill's own text: without frontmatter and without its copy of the reply rules."""
    body = SHARED_BLOCK.sub("", skill["skill_md"])
    return re.sub(r"\n{3,}", "\n\n", body).strip()


def topic_title(skill: dict) -> str:
    match = H1.search(topic_body(skill) + "\n")
    return match.group(0)[2:].strip() if match else skill["name"]


INTAKE = "INTAKE.md"  # path of the chat intake inside the chat skill


def package_files(skills: list, pkg: dict) -> dict:
    """Every file of the chat skill except SKILL.md, by path inside the skill folder."""
    files, errors = {INTAKE: pkg["chat_intake"]}, []
    for s in skills:
        base = f"topics/{s['name']}"
        files[f"{base}/TOPIC.md"] = (TOPIC_HEADER.format(name=s["name"], description=s["description"])
                                     + "\n\n" + topic_body(s) + "\n")
        for path, content in s["files"].items():
            if pathlib.PurePosixPath(path).suffix.lower() not in PACKAGE_EXT:
                errors.append(f"{s['path']}/{path}: chat apps accept only "
                              f"{', '.join(sorted(PACKAGE_EXT))} files; convert or rename it")
            elif pathlib.PurePosixPath(path).name.lower() == "skill.md":
                errors.append(f"{s['path']}/{path}: a skill may hold only one SKILL.md; rename it")
            files[f"{base}/{path}"] = content
    if errors:
        fail("The chat skill cannot be built:", errors)
    return files


def render_skill_md(skills: list, pkg: dict, rules: str, chash: str, single_file: bool) -> str:
    by_name = {s["name"]: s for s in skills}
    file_list = lambda s: ", ".join(f"topics/{s['name']}/{p}" for p in s["files"])
    always = []
    for name in pkg["always_skills"]:
        s = by_name[name]
        line = ALWAYS_LINE.format(path=f"topics/{name}/TOPIC.md", title=topic_title(s))
        always.append(line + (ALWAYS_FILES.format(files=file_list(s)) if s["files"] else ""))
    topics = []
    for s in skills:
        if s["name"] in pkg["always_skills"]:
            continue
        entry = TOPIC_ENTRY.format(name=s["name"], path=f"topics/{s['name']}/TOPIC.md",
                                   description=s["description"])
        topics.append(entry + (TOPIC_FILES.format(files=file_list(s)) if s["files"] else ""))
    missing = [f"topics/{s['name']}/{p}" for s in skills
               for p in s["skipped_files"] + s["scripts_not_loaded"]]

    head = "" if single_file else (f"---\nname: {pkg['name']}\n"
                                   f"description: {pkg['description']}\n---\n\n")
    parts = [TITLE, VERSION_LINE.format(hash=chash, homepage=pkg["homepage"])]
    if single_file:
        parts.append(SINGLE_FILE_INTRO.format(name=pkg["name"]))
    parts += [pkg["chat_note"], HOW_TO.format(intake=INTAKE, always="\n".join(always)).strip()]
    if missing:
        parts.append(NOT_INCLUDED.format(files=", ".join(missing)))
    parts += [rules.strip(), TOPICS_HEADING, "\n".join(topics)]
    text = head + "\n\n".join(parts) + "\n"
    if not single_file:  # the apps read the frontmatter as YAML: it must give back the same values
        meta = yaml.safe_load(FRONTMATTER.match(text).group(1))
        if meta != {"name": pkg["name"], "description": pkg["description"]}:
            sys.exit("package.yml: name or description does not survive as YAML frontmatter")
    return text


def fenced(path: str, content: str) -> str:
    if path.endswith(".md"):
        return content.strip() + "\n"
    lang = pathlib.PurePosixPath(path).suffix.lstrip(".") or "text"
    return f"```{lang}\n{content.rstrip()}\n```\n"


def render_single_file(skills: list, pkg: dict, rules: str, chash: str, files: dict) -> str:
    out = [render_skill_md(skills, pkg, rules, chash, single_file=True)]
    for path, content in files.items():
        out.append(f"---\n\n## File: {path}\n\n{fenced(path, content)}")
    return "\n".join(out)


def zip_entries(root: str, files: dict) -> list:
    dirs = {f"{root}/"}
    for path in files:
        parts = path.split("/")[:-1]
        for i in range(1, len(parts) + 1):
            dirs.add(f"{root}/{'/'.join(parts[:i])}/")
    return sorted(dirs | {f"{root}/{p}" for p in files})


def render_zip(root: str, files: dict) -> bytes:
    """The skill folder as a zip: the folder at the top, as Claude and ChatGPT expect."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        for entry in zip_entries(root, files):
            info = zipfile.ZipInfo(entry, date_time=ZIP_DATE)
            info.create_system = 3  # Unix, on every OS
            if entry.endswith("/"):
                info.external_attr = (0o40755 << 16) | 0x10
                z.writestr(info, b"")
            else:
                info.external_attr = 0o100644 << 16
                z.writestr(info, files[entry[len(root) + 1:]].encode("utf-8"))
    return buf.getvalue()


def zip_is_current(path: pathlib.Path, root: str, files: dict) -> bool:
    """Compare names and content, not bytes: other Python versions may write other bytes."""
    try:
        with zipfile.ZipFile(path) as z:
            if z.namelist() != zip_entries(root, files):
                return False
            return all(z.read(f"{root}/{p}") == c.encode("utf-8") for p, c in files.items())
    except (OSError, zipfile.BadZipFile):
        return False


def folder_is_current(folder: pathlib.Path, files: dict) -> bool:
    if not folder.is_dir():
        return False
    found = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
    return found == set(files) and all(  # read_text: a Windows checkout may hold CRLF
        (folder / p).read_text(encoding="utf-8") == c for p, c in files.items())


def check_package(files: dict) -> None:
    errors = []
    if len(files) > MAX_PACKAGE_FILES:
        errors.append(f"{len(files)} files; Gemini accepts at most {MAX_PACKAGE_FILES}")
    size = sum(len(c.encode("utf-8")) for c in files.values())
    if size > MAX_PACKAGE_BYTES:
        errors.append(f"{size} bytes; Gemini accepts at most {MAX_PACKAGE_BYTES}")
    if errors:
        fail("The chat skill is too large:", errors)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true",
                        help="fail if a skill or package.yml is invalid, the reply rules "
                             "drifted, or dist/ is stale")
    args = parser.parse_args()

    stale_skills = sync_shared_rules(check=args.check)
    if args.check and stale_skills:
        print("The shared reply rules are out of sync in:\n  - " + "\n  - ".join(stale_skills)
              + "\nEdit them only in cmk-consultant-reply/SKILL.md, then run: "
                "python3 scripts/build_skills_bundle.py", file=sys.stderr)
        sys.exit(1)
    for path in stale_skills:
        print(f"synced reply rules into {path}")

    skills = load_skills()
    pkg = load_package(skills)
    rules = shared_rules()
    chash = content_hash(skills, pkg)
    name = pkg["name"]

    files = {"SKILL.md": render_skill_md(skills, pkg, rules, chash, single_file=False)}
    files.update(package_files(skills, pkg))
    check_package(files)
    texts = {
        BUNDLE: render_bundle(skills, pkg, rules, chash),
        SYSTEM_PROMPT: render_system_prompt(rules, pkg),
        DIST / f"{name}.md": render_single_file(skills, pkg, rules, chash,
                                                {p: c for p, c in files.items() if p != "SKILL.md"}),
    }
    folder, zip_path = DIST / name, DIST / f"{name}.zip"
    expected = {p.name for p in texts} | {folder.name, zip_path.name}

    for s in skills:
        if s["scripts_not_loaded"]:
            print(f"note: {s['name']}: scripts not usable by the LLM: {', '.join(s['scripts_not_loaded'])}")
    if len(texts[SYSTEM_PROMPT]) > INSTRUCTIONS_SOFT_LIMIT:
        print(f"note: {rel(SYSTEM_PROMPT)} is {len(texts[SYSTEM_PROMPT])} chars; some assistants "
              f"cap custom instructions at about {INSTRUCTIONS_SOFT_LIMIT}")
    if len(files["SKILL.md"]) > SKILL_MD_SOFT_LIMIT:
        print(f"note: {name}/SKILL.md is {len(files['SKILL.md'])} chars; Anthropic recommends "
              f"at most about {SKILL_MD_SOFT_LIMIT}")

    others = sorted(p.name for p in DIST.iterdir() if p.name not in expected) if DIST.exists() else []
    if args.check:
        stale = [rel(p) for p, text in texts.items()
                 if not p.exists() or p.read_text(encoding="utf-8") != text]
        if not folder_is_current(folder, files):
            stale.append(rel(folder) + "/")
        if not zip_is_current(zip_path, name, files):
            stale.append(rel(zip_path))
        stale += [f"dist/{o} (not built by this script any more)" for o in others]
        if stale:
            fail("stale, run: python3 scripts/build_skills_bundle.py", stale)
        print("skills are in sync and dist/ is up to date")
        return

    DIST.mkdir(parents=True, exist_ok=True)
    for other in others:  # dist/ holds only generated files, e.g. an old name's package
        target = DIST / other
        shutil.rmtree(target) if target.is_dir() else target.unlink()
        print(f"removed dist/{other}")
    for path, text in texts.items():
        path.write_bytes(text.encode("utf-8"))
    if folder.exists():
        shutil.rmtree(folder)
    for path, content in files.items():
        (folder / path).parent.mkdir(parents=True, exist_ok=True)
        (folder / path).write_bytes(content.encode("utf-8"))
    zip_path.write_bytes(render_zip(name, files))
    print(f"wrote dist/: {len(skills)} skills, hash {chash}; {name}: {len(files)} files, "
          f"SKILL.md {len(files['SKILL.md'])} chars; system prompt {len(texts[SYSTEM_PROMPT])} chars")


if __name__ == "__main__":
    main()
