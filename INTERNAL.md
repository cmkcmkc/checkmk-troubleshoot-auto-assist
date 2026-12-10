# checkmk-troubleshoot-auto-assist: for Checkmk support and maintainers

The [README](README.md) is for customers. This file is for Checkmk support engineers who use
the skill on tickets, and for maintainers of this repository.

- [For support engineers](#for-support-engineers)
- [For maintainers](#for-maintainers)
- [For automation builders](#for-automation-builders)

## For support engineers

### What the skill does

The skill writes replies to customers the way Checkmk support should: it opens with
"Hello, thank you for reaching out to our Support Team." (or "Hi Alex, ..." when the
customer signs "Regards, Alex") and one or two sentences that sum up the reply, gives a
solution only when the evidence is in the ticket or in official Checkmk material that
applies to the customer's version, quotes that evidence, and otherwise requests exactly the
data needed, with commands. When a werk or the documentation explains a problem but the
customer's data does not yet show that this is what happens on their system, it gives the
explanation and requests that data too. When it is not clear which
page, rule or setting the customer means, it asks for that first, usually as a screenshot,
for every kind of request, feature requests included. It reads the title, description,
version and platform together, asks about the host or service they name, and asks what
only the customer knows when the ticket leaves it open: what exactly they observe and how
(which notification, which state), since when, whether it worked before, and what changed
then. It aims for a whole case that support could reproduce, or at least understand as a
whole: besides the error output, the rule or file that configures the failing component
(an agent bakery rule, for example), what the customer changed (before and after), the
versions and the environment. For a problem that depends on load or size (errors in busy
hours, slowness, connections between components that fail), it also asks for what rebuilds
that load: how much data the component holds, its own performance graphs over a day with
the problem, what uses it and how often, the settings that limit it, and the size of the
setup; for a busy Event Console, for example, the size of its history database, the graphs
of its service, the number of "Check event state in Event Console" services, its settings
and its rule packs. Items a requested dump already contains are named in the dump request,
not asked for twice, unless support needs them in the ticket (the history size). For
something that did not arrive, such as an event missing from the Event Console, it follows
it from its source to where it is missing and asks for evidence at each hop. It treats the
customer's own counts and suspicions as data to check, not as the cause. Everything is in
English, whatever language anyone writes in: replies to tickets, a live chat with a
customer, and answers to a support engineer. In a
ticket the customer answers later, so the reply requests every relevant item at once; in a
live chat it asks for at most two per reply. Each command item is one copy-paste block that writes one file. A
support diagnostics dump comes on top for problems that are, or may be, inside the Checkmk
site, in a distributed setup from the central site and at least one affected remote site;
not for feature requests, nor for problems outside the site, such as the HTTPS certificate
served by the operating system's Apache. On a Checkmk appliance, the appliance's own
support diagnostics, a separate file, comes on top when the device may be involved,
always for performance problems. For a question on how to monitor something, it recommends
the check Checkmk has for it (certificates: the active check check_cert), with the check's
page in the check plug-ins catalog when that link was checked, and not custom code: a local
check gets only its docs link, without an example, and only if the customer asked for it.
The catalog (checkmk.com/integrations) is read live, so new plug-ins count at once; since it
also lists plug-ins of the version in development, the reply says that the customer's
version has a plug-in only with evidence, and otherwise points to Setup > Services > Catalog
of check plug-ins in their own Checkmk. It never mentions past tickets, other customers
or ticket numbers, writes no internal remarks into the reply, and never invents a URL,
command, path or werk number. When no source answers part of the request (whether something
is supported, how it works on the customer's product, which data would show the cause), it
does not guess: it writes no reply and hands the request to a support engineer, with each
part answered or marked unknown, the evidence it found and a draft reply for what it can
answer. In a chat that hand-off goes to you, and a customer is told plainly what it cannot
answer. The same skill text is used in chat and in the ticket automation.

### In a chat

1. Import the zip as described in the README (use a `draft-v*` tag to try a test version).
2. Paste the customer's ticket: the description, the comments and the attachments. Say that
   you are a support engineer if it is not obvious.
3. The skill sends its intake form only for what the ticket does not answer. It asks you; for
   an item only the customer can give, it writes the question to the customer, ready to send.
4. It writes the reply to the customer, ready to send, and answers your own questions about
   the ticket directly.
5. **Source code, for you only.** When no werk explains the problem, the customer's major
   version is in active maintenance today and the chat has web search, the skill may add up
   to two places in Checkmk's source code (github.com/Checkmk/checkmk, at the newest patch
   release of that major version) after the reply and apart from it. Never send these to the
   customer. The reply itself never links code.

To see which skills version a chat uses, ask "Which skill and version do you use for Checkmk
requests?": it names the skill and the content hash from the top of its SKILL.md.

### In the Jira ticket automation

The ticket automation (it has its own repository and README) answers **new** tickets with
these skills, loaded from this repository at a tag. What you see on a ticket:

| You see | Meaning |
|---|---|
| A public comment | The reply, posted for the customer. Label `taa-replied-publicly` |
| An internal comment with the reply | The automation is set to post replies internally (test mode, or by choice): review it and send it yourself. Label `taa-needs-agent` |
| No reply, label `taa-needs-agent` | The model handed off, or the reply failed a check (a link that was not checked, a link to Checkmk's source code, another ticket number, a promised next step, ...). The internal note says why under *Reply*. After a hand-off it gives, under *Hand-off*, each part of the request answered or unknown, the evidence and a draft reply; after a failed check, the reply that was not posted, under *Draft reply* |
| Labels `taa-replied-publicly` and `taa-needs-agent` | The reply was posted, but a support diagnostics dump was too large to read: review the dump |
| Label `taa-skills-<hash>` | The skills version that wrote the reply (see *Trace a reply to its skills*) |
| An internal comment starting `[taa-internal-comment]` | The internal note: what did not reach the model or was cut, and why |

The internal note has up to ten parts, each listed only when it has something to say:
*Needs Checkmk support* (dumps too large to read), *Messages*, *Attachments*, *Skills*,
*Werks*, *KB*, *Docs*, *References* (what the pick model could not do), *Code* and *Reply*
(why the reply was not posted). It ends with the skills version. *Code* is for you only: up
to two places in Checkmk's source code that may explain the problem, with links, or why the
code was not searched (a werk was kept, no version, the version not in active maintenance,
GitHub not reachable).

A ticket with `taa-replied-publicly` or `taa-needs-agent` is not processed again; remove the
labels to run it again.

### Where the facts come from

| Source | In the automation | In a chat |
|---|---|---|
| The ticket: description, the reporter's comments, attachments (logs, archives, dumps, crash reports, screenshots) | Read on every run; what is left out or cut is listed in the internal note | What the person pastes or attaches |
| Werks | Checkmk's werk list (`download.checkmk.com/all_werks.json`), filtered by the customer's version, edition and product; released versions from `stable_downloads.json` | Web search on werks.checkmk.com |
| Knowledge Base | The live KB (checkmk.atlassian.net), every link checked in the run | Web search; only pages the model opened |
| User Guide | The search index of docs.checkmk.com/latest/en/ (saas for Checkmk Cloud), every link checked | Web search; only pages the model opened |
| Version lifecycle | The table on docs.checkmk.com/latest/en/cmk_versions.html#support_periods, read on every run | Web search; without it, no lifecycle notice |
| Source code (support only) | github.com/Checkmk/checkmk at the newest patch release, only when no werk fits and the version is in active maintenance; into the internal note | Web access; after the reply, for the engineer |

A model judges every werk, KB and docs candidate by meaning and passes only those that fit,
often none. The reply may link only what was passed. Without a version, no werk is cited.

### Before you trust a new setup

Run a few test tickets with replies posted internally: one where the data proves the cause,
one where it does not, one that a werk explains but the data does not show yet, a vague
one in another language than English (such as "performance problems for a while" on an
appliance), one informational question, one feature request that names no page or rule,
and one with a dump too large to read.
Every reply must:

1. Open with the greeting and thanks ("Hello, thank you for reaching out to our Support
   Team.", or "Hi <name>, ..." when the customer signs with their name), then one or two
   sentences that sum up the reply, not a restatement of the problem.
2. Quote the evidence for every cause and fix, or request data instead of guessing.
3. Ask what the customer means when the ticket does not show the page, rule or setting,
   and what they observe, since when and what changed when it does not say; request the
   rule or file that configures the failing component; request every relevant item at once (and nothing that would not change the conclusion), plus a
   diagnostics dump for problems inside the site (on the appliance, also its own when the
   device may be involved), with exact commands, one copy-paste block per item.
4. Be in English.
5. Contain no internal notes, no link to Checkmk's source code, and no mention of past
   tickets or other customers.
6. Be plain text, with no invented URL, command, path or werk number.

## For maintainers

### Layout

```
checkmk-troubleshoot-auto-assist/
├── .claude/skills/<skill>/SKILL.md          ← source: one skill per topic, with its reference files
├── package.yml                              ← source: chat skill name, description, chat note, always_skills
├── chat/INTAKE.md                           ← source: the intake form, chat skill only
├── dist/                                    ← generated by the build, never edited by hand
│   ├── checkmk-troubleshoot-auto-assist/    ← the chat skill: SKILL.md, INTAKE.md, topics/<skill>/
│   ├── checkmk-troubleshoot-auto-assist.zip ← the same folder as a zip
│   ├── checkmk-troubleshoot-auto-assist.md  ← the same skill as one file
│   ├── system_prompt.md                     ← the reply rules, for an instructions field
│   └── skills_bundle.json                   ← for automations
├── scripts/build_skills_bundle.py           ← the build
├── .github/workflows/skills-bundle.yml      ← CI: the build check; a release only when started by hand
├── README.md                                ← for customers
└── INTERNAL.md                              ← this file
```

### Where to change what

| Change | Where | Reaches |
|---|---|---|
| A topic: commands, policies, references | `.claude/skills/<skill>/` | Chat and automations |
| A new topic | A new folder `.claude/skills/cmk-<topic>/` with a SKILL.md (`name`, `description`) | Chat and automations; nothing else to register |
| The reply rules | Only between the `consultant-core` markers in `.claude/skills/cmk-consultant-reply/SKILL.md`; the build copies them into every skill | Chat and automations |
| Skills for every request | `always_skills` in `package.yml` | Chat, and automations that do not override it |
| Name, description and chat note of the chat skill | `package.yml` | Chat |
| The intake form | `chat/INTAKE.md` | Chat only, as `INTAKE.md` |
| How requests reach an automation | The automation itself, never the skills | That automation |

Rules for skill text, so one text works everywhere:

- Write for any model and any app: no vendor names, no tool names, nothing that holds only
  for one automation.
- Write each `description` to say *when* the skill applies, with the symptoms and words
  customers use: routers and the chat skill's topic list choose by it.
- Reference files must be `.md`, `.json` or `.txt`; the build stops on other types. A file
  over 150 KB is left out. Do not ship data that goes out of date (a copy of the werk list,
  a list of KB or docs pages, the lifecycle status of versions, a map of source files): tell
  the model where to look it up instead.
- Links: only checked URLs. Docs on /latest/en/ (saas, master allowed), never a version path
  or another language.

### `always_skills`

The list in `package.yml` names the skills used for every request, on top of the topics
that match it; the reply rules are used either way. The chat skill tells the model to read
them before its first reply; the bundle carries them for automations, which may override
the list for themselves.

```yaml
always_skills:
  - cmk-consultant-reply
  - cmk-diagnostics-request
  - cmk-data-gathering
  - cmk-attachments
  - cmk-version-lifecycle
```

Every listed skill adds its full text to every prompt, so list only what almost every request
needs. The order is the reading order in the chat skill. `always_skills: []` means only the
reply rules and the matching topics. The build stops if a name is not a skill or is listed
twice.

### Build

The only script is `scripts/build_skills_bundle.py`. It needs Python 3.10 or newer and PyYAML
(`pip install pyyaml`). Run it from anywhere; it finds the repository itself.

```bash
python3 scripts/build_skills_bundle.py
```

It copies the reply rules into every skill, checks every skill and `package.yml`, checks the
chat skill against the upload limits of Claude, ChatGPT and Gemini (one SKILL.md, at most 100
files and 100 MB, only `.md`, `.json` and `.txt`), and rewrites `dist/`. Expected output:

```
synced reply rules into .claude/skills/cmk-agents/SKILL.md     ← only for skills whose copy changed
...
wrote dist/: 25 skills, hash 5a2c9b8d1e06; checkmk-troubleshoot-auto-assist: 33 files, SKILL.md 16691 chars; system prompt 7972 chars
```

The hash is the content hash of the skills: the same sources always give the same hash and
the same files. If something is wrong, the build stops and names the file and what to fix;
it warns when the system prompt goes over 8,000 characters (the limit of some instruction
fields, such as custom GPTs).

```bash
python3 scripts/build_skills_bundle.py --check
```

Writes nothing. Expected output: `skills are in sync and dist/ is up to date`. It fails if a
skill or `package.yml` is invalid, a copy of the reply rules differs, or `dist/` was not
rebuilt. CI runs it on every pull request, on `main` and on `skills-v*` tags.

What each output is for:

| Output | Used by |
|---|---|
| `dist/checkmk-troubleshoot-auto-assist.zip` | Customers and engineers: the skill to import into Claude, ChatGPT, Gemini or any app with Agent Skills. Vendor-neutral: one SKILL.md, its topics and reference files |
| `dist/checkmk-troubleshoot-auto-assist/` | The same, unzipped: for Gemini, Claude Code (`~/.claude/skills/`) and other skills folders |
| `dist/checkmk-troubleshoot-auto-assist.md` | Apps without skills: the whole skill as one knowledge file |
| `dist/system_prompt.md` | Apps without skills: the reply rules for the instructions field, used with the `.md` |
| `dist/skills_bundle.json` | Automations: every skill, the reply rules, `always_skills` and `content_hash` (see *For automation builders*) |

Commit `dist/` together with the sources: tags serve the files straight from the repository.

### Versions: tags, with releases only when needed

Tags are a good way to version the skill. A tag names a fixed commit, the built files are
committed in `dist/`, so every tag serves its own zip at
`https://github.com/cmkcmkc/checkmk-troubleshoot-auto-assist/raw/<tag>/dist/checkmk-troubleshoot-auto-assist.zip`,
and customers and automations choose a version by its tag. Things to keep in mind:

- **Naming:** `skills-vX.Y.Z` for versions customers should use, `draft-vX.Y.Z` for tests.
  The README tells customers to pick the newest `skills-v` tag.
- **Never move a `skills-v` tag.** A moved tag changes the skills of everyone who uses it
  without them noticing, and other clones see it only after `git fetch --tags --force`.
  Make a new tag instead; moving a `draft-v` tag while testing is fine.
- **The tags page offers only "Source code (zip)"**, which is the whole repository, not the
  skill. The README says so and gives the raw links.
- **No "latest" link.** A release has a stable link to the newest version
  (`/releases/latest/download/<file>`); tags do not, so customers pick the newest tag
  themselves.
- **Private repository:** raw links, like release files, work only for people with access.

Releases stay optional: the CI checks every `skills-v*` tag but never makes a release by
itself. When you want release notes or a "latest" link, push the tag first, then start the
job by hand: GitHub > Actions > *skills-bundle* > *Run workflow*, and enter the tag (for
example `skills-v1.3.0`). It checks the files at that tag and creates the release with the
zip, the `.md` files and the bundle. From a terminal, the same:

```bash
gh workflow run skills-bundle.yml -f tag=skills-v1.3.0
```

### Make a new version

1. Edit on a branch: `.claude/skills/`, `package.yml` or `chat/INTAKE.md`.
2. Build, then check (see *Build*). Note the new hash.
3. Test chat: import `dist/checkmk-troubleshoot-auto-assist.zip` into your chat app, ask which
   version it uses (the new hash), and run the tests in *Before you trust a new setup*.
4. Commit everything, `dist/` included, and push.
5. Test the automation: tag the commit as a draft and point the automation at it.
   ```bash
   git tag draft-v1.3.0 <commit> && git push origin draft-v1.3.0
   ```
6. Merge, then tag the version for customers and push the tag:
   ```bash
   git log --oneline -5
   git tag skills-v1.3.0 <commit>
   git push origin skills-v1.3.0
   ```
7. Point the automation at the new tag, and tell chat users to replace their skill.
8. Optional: make a release for the tag (see *Versions*).

Roll back: point the automation at the previous tag; chat users import the zip of the
previous tag.

### Trace a reply to its skills

An automation stores the bundle's `content_hash` with every reply (the ticket automation as
the label `taa-skills-<hash>`); the chat skill shows it in its version line. To find the
commit and tags for a hash:

```bash
git fetch --tags --force
{ echo "DATE COMMIT CONTENT_HASH TAGS"; for c in $(git rev-list --all); do echo "$(git log -1 --format='%ad %h' --date=short $c) $(git show $c:dist/skills_bundle.json 2>/dev/null | grep -m1 -o '"content_hash": *"[^"]*"' | cut -d'"' -f4) $(git tag --points-at $c | paste -sd, -)"; done; } | column -t
```

One line per commit, newest first. Several commits share a hash when only other files, such
as the READMEs, changed.

## For automation builders

An automation reads `dist/skills_bundle.json` at a tag and builds a prompt per request.

| Field | Content |
|---|---|
| `content_hash` | 12 characters; the same hash always means the same skills. Store it with every reply |
| `reply_rules` | The reply rules. Put them first in the system prompt, once |
| `always_skills` | Skills for every request, from `package.yml` |
| `skills[]` | Every skill: `name`, `description`, `skill_md` (SKILL.md without frontmatter, with a copy of the rules between `consultant-core` markers), `files` (reference files up to 150 KB), `skipped_files`, `scripts_not_loaded` |
| `format_version` | `2` since `always_skills` and `reply_rules` were added |

Load skills in two steps:

1. **Router:** a small, fast model sees only the `name` and `description` of the skills that
   are not in `always_skills`, and picks the ones that match (three at most is a good limit).
2. **Answer:** the reply rules, then the picked skills and `always_skills`, each without its
   copy of the rules, plus the reference files its SKILL.md mentions.

```python
import json, re, urllib.request

REF = "skills-v1.0.0"   # the skills version: a tag
URL = ("https://raw.githubusercontent.com/cmkcmkc/checkmk-troubleshoot-auto-assist/"
       f"{REF}/dist/skills_bundle.json")
# A private repository: use https://api.github.com/repos/cmkcmkc/checkmk-troubleshoot-auto-assist/
# contents/dist/skills_bundle.json?ref=<tag> with "Accept: application/vnd.github.raw+json"
# and "Authorization: Bearer <token>".
bundle = json.load(urllib.request.urlopen(URL))
skills = {s["name"]: s for s in bundle["skills"]}
always = bundle["always_skills"]   # or your own list, to override it
RULES_COPY = re.compile(r"<!-- BEGIN consultant-core.*?<!-- END consultant-core -->\n?", re.S)

def system_prompt(request):
    menu = "\n".join(f"- {s['name']}: {s['description']}"
                     for s in bundle["skills"] if s["name"] not in always)
    picked = [n for n in ask_router(menu, request) if n in skills and n not in always][:3]
    parts = [bundle["reply_rules"]]
    for name in picked + always:
        s = skills[name]
        files = "".join(f'<file path="{p}">\n{c}\n</file>\n' for p, c in s["files"].items()
                        if p.split("/")[-1] in s["skill_md"])
        parts.append(f'<skill name="{name}">\n{RULES_COPY.sub("", s["skill_md"])}\n{files}</skill>')
    return "\n\n".join(parts)

reply = ask_answer_model(system_prompt(request), request)   # send screenshots as images
save(ticket_id, reply, bundle["content_hash"])               # to trace the reply later
```

After the skills, tell the model how requests reach it, in the automation's own prompt: who
reads the reply, whether it can browse or open files, and how attachments are given. Keep
that out of the skills, because chat users get the same skill text. The intake form
(`INTAKE.md`) is not in the bundle: a ticket form gives those facts.

Vendor APIs that run skills themselves (for example Anthropic's and OpenAI's skills APIs) can
use the zip instead of the bundle: upload it once and enable it for the requests.

### References an automation can give the model

A model without web access cites only what the request gives it. Build one list of keywords
per request and use it for every source: up to eight short phrases that name the problem by
meaning (error text, component or feature, symptom, task, in the customer's and in Checkmk's
words), plus up to two kinds of data the reply will request. Keyword search matches words,
not meaning, so let a model judge each candidate by meaning (a small one is enough: give it
the request and a short excerpt of each candidate) and pass only those it keeps, often none.
Then refuse a reply with a werk, KB or docs link you did not pass.

- **Werks:** download `https://download.checkmk.com/all_werks.json` (updated daily) per
  request. The customer's version is required; keep werks whose `versions` include the
  customer's major version or a later one; if the edition is known, the customer's edition
  must include the werk's `edition` (Community werks apply to every edition; Pro werks to
  Pro, Ultimate, Ultimate with Multi-Tenancy and Cloud; Ultimate werks to Ultimate, Ultimate
  with Multi-Tenancy and Cloud; Ultimate with Multi-Tenancy and Cloud werks only to that
  edition); `product` is `cmk`, on an appliance with a known firmware also `cma`. Note for
  each whether the customer already has the fix or which version brings it;
  `https://download.checkmk.com/stable_downloads.json` shows which versions are released.
  Rule: topic `cmk-references`, *Werks*.
- **KB:** read the KB per request through the Confluence REST API, no login:
  `https://checkmk.atlassian.net/wiki/api/v2/spaces/9470121/pages?status=current&body-format=atlas_doc_format`
  (follow `_links.next`). Split pages into sections at their headings and pass the few that
  match, each with a checked URL: the page's `_links.webui`, plus an anchor only if the
  rendered page's table of contents has that exact link. Rule: *KB articles*.
- **Docs:** download the User Guide's search index per request
  (`https://docs.checkmk.com/latest/lunr.index.en.js`; `master` for pages only the version
  in development has, `saas` for Checkmk Cloud). Rank pages with the keywords, open the best,
  split them at their headings and pass the few sections that fit, each with a checked URL
  on /latest/en/ and an anchor only from the page's "On this page". Rule: *Docs*.
- **Lifecycle:** read the table "Product lifecycle of stable versions"
  (`https://docs.checkmk.com/latest/en/cmk_versions.html#support_periods`) per request,
  compare the customer's major version's dates with today, and pass the status with its
  dates: active maintenance, passive maintenance (only versions up to 2.3.0) or end of
  life. Unreadable or unclear: pass none and say why where the customer does not see it.
  Rule: topic `cmk-version-lifecycle`.
- **Source code, support only:** never in the reply. Only when no werk fits, the version is
  known and its major version is in active maintenance today. Use the newest patch release
  of that major version: the highest `v<major>p<n>` tag without `-rc`
  (`https://github.com/Checkmk/checkmk.git/info/refs?service=git-upload-pack` lists tags
  without API quota). List the files at that tag
  (`https://api.github.com/repos/Checkmk/checkmk/git/trees/<tag>?recursive=1`, one call;
  60 calls an hour without a token), leave out tests, build and packaging files, docs,
  translations, werks and the browser front end (about 6,000 files, 30,000 to 40,000 tokens
  remain), let a model pick files by meaning (a traceback names its files directly), give it
  an outline of each file with line numbers, and let it pick at most two places. Link only a
  line from the outline, as `https://github.com/Checkmk/checkmk/blob/<tag>/<path>#L<line>`,
  in a note the customer does not see, and refuse a reply that links the source code. The
  commercial editions' own components (CMC, Livestatus proxy, DCD, reporting) are not in that
  repository. Rule: topic `cmk-references`, *Source code*.
