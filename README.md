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
an API, use a low temperature (0 to 0.3) for consistent, factual replies.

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
  vendor n8n supports. The skills and `dist/system_prompt.md` stay the same.
- Use `dist/system_prompt.md` as the answer model's system prompt; the selected skills follow.
- Set `MAX_CONTEXT_CHARS` to fit the answer model's context window, and use an answer model
  that reads images.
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

1. **Router.** The model sees only each skill's `name` and `description` and picks up to `MAX_SKILLS` skills. Use a cheap, fast model here.
2. **Answer.** The selected skills' full `SKILL.md`, plus any files that SKILL.md mentions by path or file name, go into the system prompt of the answer model.

Because the router depends on the `description` frontmatter, write each description to say *when* the skill applies. Include the symptoms and keywords a customer would actually use.

Every skill already contains the reply rules, so they apply even when the router does not pick `cmk-consultant-reply`. If prompt size matters, the copies of the rules block in the selected skills are identical, so the **Assemble Skill Context** node can keep the first and drop the rest.

Scripts inside skills (`.py`, `.sh`) are not executed. The bundle lists them, and the model is told to describe what they would check instead.

## Updating skills (versioned)

1. Edit the skills on a branch. To change the reply rules, edit only the `consultant-core` block in `cmk-consultant-reply/SKILL.md`.
2. Run `pip install pyyaml && python scripts/build_skills_bundle.py`. It copies the reply rules into every skill and rewrites the three files in `dist/`.
3. Commit the result, including the updated SKILL.md files and `dist/`.
4. Open a PR. CI runs `--check`, which fails if a skill is invalid (missing name or description, duplicate names), if a copy of the reply rules differs from the source, or if `dist/` was not rebuilt.
5. Merge, then tag the release: `git tag skills-v1.3.0 && git push --tags`. The release page offers `skills_bundle.json`, `skills_all.md` and `system_prompt.md` for download.
6. In n8n, set `SKILLS_REF` in the **Config** node to `skills-v1.3.0`.

For rollback, set `SKILLS_REF` back to the previous tag. For testing, use a separate copy of the workflow with `SKILLS_REF = main` or a branch name, pointed at a test project.

The reply contains only text for the customer. To trace a reply back to the skills that produced it, the workflow records `SKILLS_REF` and the bundle's content hash on the issue, for example as an issue property or a label such as `skills-<hash>`, never in the reply.

## Setup in n8n

**Config node**

- `JIRA_BASE_URL`: your Jira base URL.
- `GITHUB_OWNER` and `GITHUB_REPO`: the skills repo.
- `SKILLS_REF`: the tag, branch or commit to read skills from.
- `COMMENT_MODE`: how the reply reaches the customer.
  - `servicedesk` for a Jira Service Management project. The reply is posted through `/rest/servicedeskapi/request/{issueKey}/comment` with `public: true`, so the customer sees it.
  - `plain` for a plain Jira project. The reply is posted through `/rest/api/2/issue/{issueKey}/comment` with no visibility restriction.
- `MAX_SKILLS` and `MAX_CONTEXT_CHARS`: limits on how much skill content goes into one prompt.

**Credentials**

| Node | Credential |
|---|---|
| Get Issue | Jira Server/DC PAT |
| Post Reply, Add Processed Label | HTTP Bearer Auth with a Jira PAT (the bot account) |
| Fetch Skills Bundle | n8n *GitHub API* credential with a fine-grained token: read-only *Contents* on the skills repo |
| Router Model, Answer Model | The credential of the LLM vendor you chose for each node |

The n8n host must be able to reach `api.github.com`. If it cannot, mirror the repo to GCS or an internal Git server and change only the URL in **Fetch Skills Bundle**.

**Models.** Both models are set in their own nodes and can be switched independently. Use a small, fast model for the router and the strongest available model that reads images for the answer. See *Using the skills with each LLM vendor*.

**Production triggers.** Create two Jira webhooks pointing at the **Jira Webhook** node's production URL:

- *Issue created*, with the JQL `project = SUP AND labels != ai-triaged`, for the first reply.
- *Comment created*, with the JQL `project = SUP`, for every later reply in the conversation.

Jira Server webhooks are unauthenticated, so do one or both of the following:

- Keep the n8n URL internal.
- Add a secret query parameter to the URL and check it in an IF node right after the webhook.

## The conversation

Each run gives the answer model the issue's whole public conversation: the description, every public comment from oldest to newest, and the attachments. Nothing else goes in: no internal comments, no other issues, no ticket history. The skills work only from the conversation with this customer.

## Loop and duplicate protection

- *Issue created*: the issue is skipped if it already has `PROCESSED_LABEL`. After the first reply, the workflow adds the label.
- *Comment created*: the run is skipped when the new comment was written by the bot account, so the bot never answers itself.

Identify the bot's own comments by their author, never by a marker text inside the reply: the customer reads every word of it.

## Later stages

- **Attachments.** Download them in a separate branch, extract text from logs and crash reports, and append the excerpts to `userPrompt` in **Assemble Skill Context**. Pass screenshots as images to the answer model. Until attachments are passed, the model cannot see them and may ask for data the customer has already attached.
- **Quality loop.** Have agents rate posted replies, for example with a label `ai-reply-good` or `ai-reply-bad`, and review the bad ones alongside the recorded skills hash to see which skill needs work.
