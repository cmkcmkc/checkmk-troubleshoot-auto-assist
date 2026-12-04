# Checkmk consultant skills

These skills turn an LLM into a Checkmk consultant that talks directly with Checkmk customers
(end users). Every reply goes to the customer exactly as written: there is no internal
comment, no draft for an agent to review, and no notes for support staff. Replies draw only on
the conversation with the customer and on official Checkmk material. The skills hold no data
about past tickets, and none is ever provided to them.

They work with Anthropic Claude, OpenAI ChatGPT, Google Gemini, other vendors and self-hosted
models, and in the n8n Jira workflow described below.

This kit has two parts:

- `n8n_jira_skills_triage.json`: the n8n workflow. Import it in n8n with *Workflows → Import from file*.
- Everything else belongs in a GitHub repo that holds your skills, for example `your-org/support-skills`.

```
support-skills/
├── .claude/skills/<skill>/SKILL.md   ← the skills; each folder works on its own
├── .claude/skills/<skill>/...        ← reference files the SKILL.md points to
├── dist/skills_bundle.json           ← generated; n8n reads only this file
├── dist/skills_all.md                ← generated; all skills in one file, for chat assistants
├── dist/system_prompt.md             ← generated; the reply rules as a system prompt
├── scripts/build_skills_bundle.py
└── .github/workflows/skills-bundle.yml
```

## What a reply does

Every reply is written by a Checkmk consultant and addressed to the customer:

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
  room for the conversation. Send only the matching skills from `dist/skills_bundle.json`, as
  the n8n workflow does.
- On platforms that read SKILL.md folders (the Agent Skills format), copy the folders from
  `.claude/skills` as they are.
- A model without image input cannot read screenshots and treats them as missing data.
  Extract their text first, or use a model that reads images.

### n8n, and switching its model

- The router model sees only each skill's name and description; the answer model gets the
  selected skills. Both are set in their own nodes and can be switched independently, to any
  vendor n8n supports. The skills stay the same.
- The workflow takes the reply rules from `cmk-consultant-reply` in the bundle (the same text
  as `dist/system_prompt.md`) and puts them first in the answer model's system prompt; the
  selected skills follow.
- Set `MAX_CONTEXT_CHARS` to fit the answer model's context window, and use an answer model
  that reads images: screenshots reach it as images.
- Before a new model answers customers, run it against a test project (see *Updating skills*)
  and check its replies with the list below.

### Checking a model's replies

Run a few test conversations through a new model or platform before customers see its
replies: one where the data proves the cause, one where it does not, and one informational
question. Every reply must:

1. Open with a short technical restatement of the problem.
2. Quote the evidence for every cause and fix, or request data instead of guessing.
3. Request at most two items plus a diagnostics dump, with exact commands.
4. Contain no internal notes and no mention of past tickets or other customers.
5. Be plain text, with no invented URL, command, path or werk number.

## How skills are loaded in n8n

Most models do not understand skill folders, so the workflow reproduces progressive disclosure in two steps:

1. **Router.** The skills in `ALWAYS_SKILLS` (the reply rules with their examples, the dump and data-request policy, the data-gathering commands, attachment handling and version lifecycle) are always loaded. The router model sees only the name and description of the other skills and picks up to `MAX_SKILLS` topic skills. Use a cheap, fast model here.
2. **Answer.** The reply rules go first in the answer model's system prompt, once. Then come the full `SKILL.md` of the topic skills and the always-loaded skills, each without its copy of the rules, plus any files that SKILL.md mentions by path or file name.

Because the router depends on the `description` frontmatter, write each description to say *when* the skill applies. Include the symptoms and keywords a customer would actually use.

Scripts inside skills (`.py`, `.sh`) are not executed. The bundle lists them, and the model is told not to mention them.

## Updating skills (versioned)

1. Edit the skills on a branch. To change the reply rules, edit only the `consultant-core` block in `cmk-consultant-reply/SKILL.md`.
2. Run `pip install pyyaml && python scripts/build_skills_bundle.py`. It copies the reply rules into every skill and rewrites the three files in `dist/`.
3. Commit the result, including the updated SKILL.md files and `dist/`.
4. Open a PR. CI runs `--check`, which fails if a skill is invalid (missing name or description, duplicate names), if a copy of the reply rules differs from the source, or if `dist/` was not rebuilt.
5. Merge, then tag the release: `git tag skills-v1.3.0 && git push --tags`. The release page offers `skills_bundle.json`, `skills_all.md` and `system_prompt.md` for download.
6. In n8n, set `SKILLS_REF` in the **Config** node to `skills-v1.3.0`.

For rollback, set `SKILLS_REF` back to the previous tag. For testing, use a separate copy of the workflow with `SKILLS_REF = main` or a branch name, pointed at a test project.

The reply contains only text for the customer. To trace a reply back to the skills that produced it, the workflow adds the label `skills-<hash>` (the bundle's content hash) to the issue, never anything in the reply.

## Setup in n8n

The workflow answers **new tickets only**: one reply per ticket. Later comments from the customer are not answered.

**Flow:** Jira Automation → Config → Wait for Attachments → Get Issue → Normalize Ticket → Fetch Skills Bundle → Skill Router → Plan Attachments → Download Attachment → Read Attachments → Assemble Skill Context → Write Reply → Format Reply → Post Reply → Add Labels.

**Config node**

- `JIRA_BASE_URL`: your Jira base URL.
- `GITHUB_OWNER` and `GITHUB_REPO`: the skills repo.
- `SKILLS_REF`: the tag, branch or commit to read skills from.
- `COMMENT_MODE`: how the reply reaches the customer.
  - `servicedesk` for a Jira Service Management project. The reply is posted through `/rest/servicedeskapi/request/{issueKey}/comment` with `public: true`, so the customer sees it.
  - `plain` for a plain Jira project. The reply is posted through `/rest/api/2/issue/{issueKey}/comment` with no visibility restriction.
- `PROCESSED_LABEL`: added after a reply is posted.
- `HANDOFF_LABEL`: added instead of a reply when the model hands the ticket to an agent or the reply fails a check.
- `ALWAYS_SKILLS`, `MAX_SKILLS` and `MAX_CONTEXT_CHARS`: which skills are always loaded, how many topic skills the router may add, and the limit on skill content in one prompt.
- `WAIT_MINUTES`: how long to wait after the ticket is created before reading it, so files the customer adds in a first comment are included. Manual Test does not wait.
- `MAX_ATTACHMENT_MB` and `MAX_IMAGES`: larger files are not downloaded; images beyond the limit are not shown to the model.
- `DRY_RUN`: `true` posts the reply as an internal comment, visible to agents only, and adds the same labels; remove the labels to run the same ticket again. A handoff adds no label in a dry run. Set it to `false` to go live: the reply is then posted as a public comment.

**No n8n server settings are needed.** **Read Attachments** unpacks archives with its own code, so the workflow runs on an n8n instance where you can only edit workflows and credentials.

**Credentials**

| Node | Credential |
|---|---|
| Jira Automation | n8n *Header Auth* credential: a header name and a long random value, the same as in the Automation rule |
| Get Issue | Jira Server/DC PAT |
| Download Attachment, Post Reply, Add Labels | HTTP Bearer Auth with a Jira PAT (the bot account; it must be an agent on the service desk) |
| Fetch Skills Bundle | n8n *GitHub API* credential with a fine-grained token: read-only *Contents* on the skills repo |
| Vertex Router Model, Vertex Answer Model | The credential of the LLM vendor you chose for each node |

The n8n host must be able to reach `api.github.com`. If it cannot, mirror the repo to GCS or an internal Git server and change only the URL in **Fetch Skills Bundle**.

**Models.** Both models are set in their own nodes and can be switched independently. Use a small, fast model for the router and the strongest available model that reads images for the answer. **Write Reply** is an AI Agent node without tools: it makes one model call and passes every image on its input to the model. See *Using the skills with each LLM vendor*.

**Trigger: a Jira Automation rule.** In the SUP project, create a rule:

1. Trigger: *Issue created*.
2. Action: *Send web request*.
   - URL: the production URL of the **Jira Automation** node.
   - HTTP method: `POST`.
   - Headers: the header name and value from the n8n Header Auth credential.
   - Web request body: *Custom data*, `{"issueKey": "{{issue.key}}"}`.
3. Activate the workflow in n8n, then enable the rule.

## What the model sees

- The ticket description, and the comments the reporter added within `WAIT_MINUTES` (often only to attach files).
- The reporter's attachments:
  - PNG, JPEG and WebP images are passed to the model as images.
  - Text files, in UTF-8 or UTF-16, go into the prompt. Long files are cut to their start, their lines that mention errors or warnings, and their end.
  - Archives (.tar.gz, .tgz, .tar, .gz, .zip, and archives inside them) show their file list, and the most useful text files in them are read: logs first, then files about versions, status and errors. Only the first 200 MB of an archive's unpacked content is read; the model is told when the list is incomplete.
  - Two archives are told apart by file name. A crash report (`Checkmk_Crash*.tar.gz`) contains `crash.info`, which is read first. A support diagnostics dump has `sddump` in its name (customers may rename it, so `sddump` is matched anywhere in the name, in any case). With the GUI's default ticks it also holds the latest crash report of each type, nested under `var/check_mk/crashes/`. Its `file_size.csv`, the list of every file in the site, is shown as a digest: the files and folders in `tmp/`, the files under `local/`, the most recently changed files under `etc/`, and the largest files.
  - PDFs, other image formats, binaries, .xz/.bz2/.7z/.rar archives and files above `MAX_ATTACHMENT_MB` are listed by name, marked as not readable. The model never asks for them again.

Nothing else goes in: no internal comments, no attachments added by agents, no other issues and no ticket history.

## Problem statement before the support diagnostics dump

A support diagnostics dump is analyzed only against a clear problem statement. The **Skill Router** checks the title, description and the reporter's comments for what happens, where and in which environment, since when, how to reproduce it and what was expected. If the statement is not clear and an sddump is attached, **Plan Attachments** does not download the dump, and the reply confirms that we received it and asks only for the missing parts of the problem statement, with no other data request. If the router returns no verdict, the statement counts as clear. The same rule is in `cmk-diagnostics-request`, so it also applies outside n8n.

## Duplicate protection and handoff

- A ticket that already has `PROCESSED_LABEL` or `HANDOFF_LABEL` is skipped.
- Before posting, **Format Reply** blocks a reply that is empty, looks like JSON, mentions another ticket number, or refers to other customers or internal notes.
- When the model cannot answer correctly without content it cannot see, such as a PDF, it answers `NO_REPLY`. Then nothing is posted and the ticket gets `HANDOFF_LABEL`, so an agent picks it up.

## Later stages

- **Follow-up comments.** Answer later customer comments with a second rule on *Issue commented*. The workflow then also needs public-comment filtering and a check that the bot never answers itself.
- **PDFs.** Extract their text, for example with n8n's *Extract from File* node, and add it to **Read Attachments**.
- **Quality loop.** Have agents rate posted replies, for example with a label `ai-reply-good` or `ai-reply-bad`, and review the bad ones alongside the recorded skills hash to see which skill needs work.
