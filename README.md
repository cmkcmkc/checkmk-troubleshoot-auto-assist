# Checkmk troubleshoot-auto-assist AI Skills

These skills turn an LLM into a Checkmk support that talks directly with Checkmk customers
(end users). Every reply goes to the customer exactly as written: there is no internal
comment, no draft for an agent to review, and no notes for support staff. Replies draw only on
the conversation with the customer and on official Checkmk material. The skills hold no data
about past tickets, and none is ever provided to them.

They work with Anthropic Claude, OpenAI ChatGPT, Google Gemini, other vendors and self-hosted
models, and in automations. This repository holds only the skills.

```
checkmk-troubleshoot-auto-assist/
├── .claude/skills/<skill>/SKILL.md   ← the skills; each folder works on its own
├── .claude/skills/<skill>/...        ← reference files the SKILL.md points to
├── dist/skills_bundle.json           ← generated; automations read this file
├── dist/skills_all.md                ← generated; all skills in one file, for chat assistants
├── dist/system_prompt.md             ← generated; the reply rules as a system prompt
├── scripts/build_skills_bundle.py
└── .github/workflows/skills-bundle.yml
```

## What a reply does

Every reply is written by a Checkmk support and addressed to the customer:

1. It restates the problem in technical terms, so the customer knows it was understood.
2. It gives a solution only when the evidence is in the conversation (log line, error text,
   screenshot value, agent output) or in Checkmk docs or werks for the customer's version, and
   it quotes that evidence for every cause and fix.
3. Otherwise it requests exactly the data needed, at most two items plus a support
   diagnostics dump, with the commands to collect them.
4. It never mentions past tickets, other customers or ticket numbers.

The rules live once, between the `consultant-core` markers in
`.claude/skills/cmk-consultant-reply/SKILL.md`. The build copies that block to the top of every
other SKILL.md, so the rules apply whichever skills a router picks and whichever single folder
someone imports. Edit the block only in `cmk-consultant-reply`; CI fails if a copy differs.

## Using the skills with each LLM vendor

### What every setup needs

| Need | Why | How |
|---|---|---|
| The reply rules, always in context | They set the voice, the evidence rules and the data requests | Put `dist/system_prompt.md` into the system prompt or instructions field, or use skill folders, which carry the rules |
| The topic skills | Commands, paths and policies for each problem area | Skill folders, `dist/skills_all.md`, or the matching skills from `dist/skills_bundle.json` |
| The whole conversation | The model works only from what it can see | The customer's first message, every later message in order, and all attachments |
| Image input | Screenshots are primary evidence | A model that reads images; send screenshots as images and logs or command output as text |
| Web access (optional) | Lets the model verify werks, docs pages and source code lines | Turn on the platform's web search; without it, the skills cite only their local indexes |

Never add past tickets, ticket history or other customers' data to the context. The rules
forbid referring to them, so they can only distract the model. When you call a model through
an API, use a low temperature (0 to 0.3) for consistent, factual replies. Exception: for
Gemini 3 models, keep the default temperature of 1, as Google recommends.

`dist/skills_all.md` holds every skill and reference file except
`references/werks_index.jsonl` (7 MB), which only tools that can search local files can use.
It is about 40,000 tokens.

### Anthropic Claude

- **Claude Code.** Open this repo. The skills in `.claude/skills` load automatically.
- **Claude apps (claude.ai, desktop).** Either:
  - Skills: zip a skill folder (the folder itself, with its SKILL.md and `references/`) and
    upload it as a custom skill. Upload `cmk-consultant-reply` and the topic skills you need;
    each one carries the reply rules. Custom skills must be enabled for your account.
  - Project: paste `dist/system_prompt.md` into the project instructions and add
    `dist/skills_all.md` to the project knowledge.
- **Claude API.** System prompt: `dist/system_prompt.md`, followed by the matching skills from
  `dist/skills_bundle.json` or all of `dist/skills_all.md`. Send screenshots as image blocks.
  Add the web search tool if you want werks and docs verified.

### OpenAI (ChatGPT and the API)

- **Custom GPT.** Instructions: paste `dist/system_prompt.md`; it fits the 8,000-character
  limit. Knowledge: upload `dist/skills_all.md`. Capabilities: turn on web search so the GPT
  can verify werks and docs. A GPT searches its knowledge files rather than reading them whole,
  which is why the reply rules go into the instructions.
- **ChatGPT Projects.** Project instructions: `dist/system_prompt.md`. Project file:
  `dist/skills_all.md`.
- **OpenAI API.** System or developer message: `dist/system_prompt.md`, followed by the
  matching skills or all of `dist/skills_all.md`. Send screenshots as image inputs. Add the web
  search tool if you want werks and docs verified.

### Google Gemini

- **Gems.** Instructions: paste `dist/system_prompt.md`. Knowledge: upload
  `dist/skills_all.md`. Like a GPT, a Gem looks things up in its files rather than reading them
  whole, so the reply rules must be in the instructions.
- **Google AI Studio and Vertex AI.** System instruction: `dist/system_prompt.md`, followed by
  the matching skills or all of `dist/skills_all.md`. Send screenshots as image parts. Turn on
  grounding with Google Search if you want werks and docs verified.

### Other vendors and self-hosted models

For Mistral, Llama, Qwen, Microsoft Copilot Studio and any other platform:

- Instructions or system prompt: `dist/system_prompt.md`. Knowledge or context:
  `dist/skills_all.md`.
- With a context window under about 64,000 tokens, `dist/skills_all.md` leaves too little
  room for the conversation. Send only the matching skills from `dist/skills_bundle.json`.
- On platforms that read SKILL.md folders (the Agent Skills format), copy the folders from
  `.claude/skills` as they are.
- A model without image input cannot read screenshots and treats them as missing data.
  Extract their text first, or use a model that reads images.

### Checking a model's replies

Run a few test conversations through a new model or platform before customers see its
replies: one where the data proves the cause, one where it does not, and one informational
question. Every reply must:

1. Open with a short technical restatement of the problem.
2. Quote the evidence for every cause and fix, or request data instead of guessing.
3. Request at most two items plus a diagnostics dump, with exact commands.
4. Contain no internal notes and no mention of past tickets or other customers.
5. Be plain text, with no invented URL, command, path or werk number.

## For automations: the skills bundle

`dist/skills_bundle.json` is the one file an automation needs. It holds every skill with its
`name`, `description`, full `SKILL.md`, the reference files that SKILL.md points to, and the
names of scripts that cannot run outside a shell. Its `content_hash` changes only when a skill
changes.

An automation reads the bundle at a tag (see *Updating skills*) and loads skills in two steps,
the way Claude's progressive disclosure does:

1. **Router.** A small model sees only each skill's `name` and `description` and picks the
   skills that match the request.
2. **Answer.** The reply rules (the `consultant-core` block, the same text as
   `dist/system_prompt.md`) go first in the answer model's system prompt, once. The full
   `SKILL.md` of the chosen skills follows, plus the files it mentions by path or file name.

Because a router chooses by `description` alone, write each description to say *when* the
skill applies, with the symptoms and keywords a customer would actually use.

Scripts inside skills (`.py`, `.sh`) cannot run in an automation; the bundle lists them so the
automation can tell the model not to mention them.


## Updating skills (versioned)

1. Edit the skills on a branch. To change the reply rules, edit only the `consultant-core` block in `cmk-consultant-reply/SKILL.md`.
2. Run `pip install pyyaml && python scripts/build_skills_bundle.py`. It copies the reply rules into every skill and rewrites the three files in `dist/`.
3. Commit the result, including the updated SKILL.md files and `dist/`.
4. Open a PR. CI runs `--check`, which fails if a skill is invalid (missing name or description, duplicate names), if a copy of the reply rules differs from the source, or if `dist/` was not rebuilt.
5. Merge, then tag the commit and push the tag (see below).
6. Point each automation at the new tag.

Automations read `dist/skills_bundle.json` at the tag directly. Tags named `skills-v*` also get a release page with `skills_bundle.json`, `skills_all.md` and `system_prompt.md` for download; other tags, such as `draft-v*`, do not.

### Publish the skills with a tag

Find the commit to publish:

```bash
git log --oneline -5          # or: git rev-parse HEAD
```

**A new tag (recommended).** Old tags keep pointing where they did, so the tag in an old run still means the same skills.

```bash
git tag draft-v0.0.3 0325fac
git push origin draft-v0.0.3
```

Then point the automations at `draft-v0.0.3`.

**Move an existing tag.** Automations pick up the new commit without a configuration change, but the tag no longer identifies the skills of earlier runs; only the hash label does.

```bash
$ git tag -f draft-v0.0.2 0325fac97dbd135fb2908b9e3f0c6ec19d2dc784
Updated tag 'draft-v0.0.2' (was db772e2)
$ git push -f origin draft-v0.0.2
To https://github.com/cmkcmkc/checkmk-troubleshoot-auto-assist.git
 + db772e2...0325fac draft-v0.0.2 -> draft-v0.0.2 (forced update)
```

Other clones see a moved tag only after `git fetch --tags --force`.

For rollback, point the automations back at the previous tag. For testing, point a test copy at `main` or a branch.

### Trace a reply to its skills

A reply contains only text for the customer. To trace it, an automation records the bundle's `content_hash` outside the reply. The hash comes from the skills' content, so the same hash always means the same skills, even if a tag was moved later; a commit that changes only the README keeps the same hash.

To find the commit and tag for a hash, run this in the repository:

```bash
{ echo "DATE COMMIT CONTENT_HASH TAGS"; for c in $(git rev-list --all); do echo "$(git log -1 --format='%ad %h' --date=short $c) $(git show $c:dist/skills_bundle.json 2>/dev/null | grep -m1 -o '"content_hash": *"[^"]*"' | cut -d'"' -f4) $(git tag --points-at $c | paste -sd, -)"; done; } | column -t
```

It prints one line per commit, newest first, for example:

```
DATE        COMMIT   CONTENT_HASH  TAGS
2026-12-04  0325fac  955180c6e909  draft-v0.0.2
2026-12-02  db772e2  3156099af79f
2026-12-02  54d27e5  e87b42c2a567
2026-12-02  0a8c8e6  0f156803a976
2026-11-26  dbd29ef  435e28fa9d03  draft-v0.0.1
```

Find the row with the label's hash; its commit holds the skills that wrote the reply. Several commits can share a hash when only non-skill files changed. Run `git fetch --tags --force` first, so the list includes the latest commits and tags. On GitHub, `https://github.com/cmkcmkc/checkmk-troubleshoot-auto-assist/blob/<commit or tag>/dist/skills_bundle.json` shows `content_hash` on line 2.
