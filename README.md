# Jira ticket triage with skills on Vertex AI (n8n)

This kit has two parts:

- `n8n_jira_skills_triage.json`: the n8n workflow. Import it in n8n with *Workflows → Import from file*.
- Everything else belongs in a GitHub repo that holds your skills, for example `your-org/support-skills`.

```
support-skills/
├── .claude/skills/<skill>/SKILL.md   ← your skills, unchanged (still work in Claude Code)
├── .claude/skills/<skill>/...        ← reference files the SKILL.md points to
├── dist/skills_bundle.json           ← generated; n8n reads only this file
├── scripts/build_skills_bundle.py
└── .github/workflows/skills-bundle.yml
```

## How skills are loaded

Gemini does not understand skill folders, so the workflow reproduces Claude's progressive disclosure in two steps:

1. **Router.** The model sees only each skill's `name` and `description` and picks up to `MAX_SKILLS` skills. Use a cheap, fast model here.
2. **Answer.** The selected skills' full `SKILL.md`, plus any files that SKILL.md mentions by path or file name, go into the system prompt of the answer model.

Because the router depends on the `description` frontmatter, write each description to say *when* the skill applies. Include the symptoms and keywords a customer would actually use.

Scripts inside skills (`.py`, `.sh`) are not executed. The bundle lists them, and the model is told to describe what they would check instead.

## Updating skills (versioned)

1. Edit the skills on a branch.
2. Run `pip install pyyaml && python scripts/build_skills_bundle.py`.
3. Commit the result, including `dist/skills_bundle.json`.
4. Open a PR. CI runs `--check`, which fails if a skill is invalid (missing name or description, duplicate names) or if the bundle was not rebuilt.
5. Merge, then tag the release: `git tag skills-v1.3.0 && git push --tags`.
6. In n8n, set `SKILLS_REF` in the **Config** node to `skills-v1.3.0`.

For rollback, set `SKILLS_REF` back to the previous tag. For testing, use a separate copy of the workflow with `SKILLS_REF = main` or a branch name.

Every Jira comment shows the skills ref and the bundle's content hash. You can always see which skill version produced which reply.

## Setup in n8n

**Config node**

- `JIRA_BASE_URL`: your Jira base URL.
- `GITHUB_OWNER` and `GITHUB_REPO`: the skills repo.
- `SKILLS_REF`: the tag, branch or commit to read skills from.
- `COMMENT_MODE`:
  - `servicedesk` if SUP is a Jira Service Management project. The comment is posted through `/rest/servicedeskapi/...` with `public: false`, which makes it internal.
  - `visibility` for a plain Jira project. The comment is restricted to the role in `COMMENT_VISIBILITY_ROLE`.
- `MAX_SKILLS` and `MAX_CONTEXT_CHARS`: limits on how much skill content goes into one prompt.

**Credentials**

| Node | Credential |
|---|---|
| Get Issue | Jira Server/DC PAT |
| Post Internal Comment, Add Processed Label | HTTP Bearer Auth with a Jira PAT (the bot account) |
| Fetch Skills Bundle | n8n *GitHub API* credential with a fine-grained token: read-only *Contents* on the skills repo |
| Vertex Router Model, Vertex Answer Model | Google service account |

The n8n host must be able to reach `api.github.com`. If it cannot, mirror the repo to GCS or an internal Git server and change only the URL in **Fetch Skills Bundle**.

**Models.** Both models are set in their own nodes and can be switched independently. Use a small, fast model for the router and the strongest available model for the answer.

**Production trigger.** Create a Jira webhook on the *Issue created* event, with the JQL `project = SUP AND labels != ai-triaged`, pointing at the **Jira Webhook** node's production URL. Jira Server webhooks are unauthenticated, so do one or both of the following:

- Keep the n8n URL internal.
- Add a secret query parameter to the URL and check it in an IF node right after the webhook.

## Loop and duplicate protection

A ticket is skipped if either of these is true:

- It already has `PROCESSED_LABEL`.
- One of its comments contains `BOT_MARKER`.

After posting, the workflow adds the label. Re-running on the same ticket does nothing until you remove the label.

## Later stages

- **Attachments.** Download them in a separate branch, extract text from logs and crash reports, and append the excerpts to `userPrompt` in **Assemble Skill Context**. For screenshots, pass them as images to Gemini.
- **Customer replies.** Add a second webhook on *comment created*. Include the conversation thread in the prompt, and adjust the loop guard so it only skips when the *last* comment is from the bot.
- **Quality loop.** Have agents react to drafts, for example with a label `ai-draft-good` or `ai-draft-bad`, and review the bad drafts alongside the skills hash to see which skill needs work.
