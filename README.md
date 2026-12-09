# Checkmk troubleshoot auto-assist

A skill for AI chat apps that helps you troubleshoot Checkmk. Import it into Claude, ChatGPT,
Gemini or another AI assistant, describe your problem, and the assistant works on it the way
Checkmk support does: it reads your error messages, logs and screenshots, explains the cause
when your data proves it, and otherwise tells you exactly which data would show it and how to
collect it.

## How it helps you

- **It starts from your data.** It reads what you paste or attach: error text, logs, agent
  output, screenshots, crash reports and support diagnostics dumps. A screenshot counts as
  evidence; it reads the names, values and times in it.
- **It shows its evidence.** For every cause and fix it quotes the line, value or error from
  your data, or links the Checkmk documentation, Knowledge Base article or werk (Checkmk's
  change note for a fix) that applies to your version. When you ask how to monitor
  something, it recommends the check plug-in Checkmk has for it, with its page in the
  catalog of check plug-ins.
- **It does not guess.** If it is not clear which page, rule or setting you mean, it asks
  you to show it first, usually with a screenshot. If your data does not prove the cause
  yet, it asks for at most two specific items at a time, with the exact command or menu
  path for your version, edition and platform, and says what each will show. It does not offer "you could try" lists.
- **It knows your version.** Commands, paths and features match the version you run. If a
  fix exists, it names the werk and the version that brings it. If your version is no
  longer maintained, it tells you so at the end of its answer.
- **It covers Checkmk broadly:** agents, SNMP, special agents and cloud monitoring,
  notifications, distributed monitoring, the Event Console, rules and service discovery, the
  GUI and dashboards, performance, updates, sites and backup, users, LDAP and SAML, the REST
  API and Livestatus, BI and reporting, integrations, the appliance, crash reports and CVE
  questions.

## What to expect

1. **A short form first.** After you start, the assistant sends a numbered list of ten
   questions, one line each: version, edition, product, platform, what happens, what should
   happen, your environment, since when and what you tried, screenshots, and steps to
   reproduce. Answer what you can, for example "1. 2.4.0p30, 2. Pro, ...", and write
   "unknown" for the rest. If a step is unclear, ask, for example "help with step 1", and it
   explains where to find the answer.
2. **A check of your answers.** It asks again only for what is missing, such as a version
   without its patch level (2.4.0p30, not 2.4), and sums up your problem in one sentence for
   you to confirm.
3. **An answer:**
   - a solution, when your data proves the cause: the cause, numbered steps to fix it, and
     how to check that it worked; or
   - a data request, when it does not yet: what your data already shows, and the one or two
     items it needs next, often with a support diagnostics dump.

   If the documentation or a werk explains the problem, but your data does not show yet
   that this is what happens on your system, you get both: the explanation and the data
   request.
4. **Follow-up.** Send the requested data in the same chat. The assistant reads it and
   continues until the cause is proven.

For a general question (how a feature works, whether a CVE affects you, which version has a
feature) it asks only for what the answer depends on, usually the version and edition, and
answers from official Checkmk sources.

The assistant can be wrong. Check commands before you run them on a production system, and
do not paste passwords, API keys or other secrets: remove them from logs and output first.

## Download

Every version of the skill has a tag. Open the
[tags page](https://github.com/cmkcmkc/checkmk-troubleshoot-auto-assist/tags) and pick the
newest `skills-v...` tag (tags starting with `draft-` are test versions). Download the skill
for that tag, replacing `<tag>` with its name, for example `skills-v1.0.0`:

| File | Use it for |
|---|---|
| `https://github.com/cmkcmkc/checkmk-troubleshoot-auto-assist/raw/<tag>/dist/checkmk-troubleshoot-auto-assist.zip` | Claude, ChatGPT, Gemini and other apps with skills |
| `https://github.com/cmkcmkc/checkmk-troubleshoot-auto-assist/raw/<tag>/dist/checkmk-troubleshoot-auto-assist.md` | Apps without skills: the whole skill as one file |
| `https://github.com/cmkcmkc/checkmk-troubleshoot-auto-assist/raw/<tag>/dist/system_prompt.md` | Apps without skills: the instructions, used together with the `.md` file |

The "Source code (zip)" and "Source code (tar.gz)" links on the tags page are not the skill:
they download the whole repository.

## What your AI app needs

| Setting | Why |
|---|---|
| **Skills**, or a project or assistant with custom instructions and a knowledge file | To load the skill. In Claude, skills need *Code execution and file creation* turned on |
| **Image input** | Screenshots are evidence. Without it, paste the text from your screenshots instead |
| **Web search** (recommended) | To look up werks on werks.checkmk.com, Knowledge Base articles, the Checkmk User Guide and the catalog of check plug-ins, and the current maintenance status of your version. Without it, the assistant still troubleshoots from your data, but gives no werk numbers and almost no links, and cannot say whether your version is still maintained |
| **File upload** | To attach logs, agent output and dumps. Very large files: attach the part around the error, or compress them |
| **A large context window** (64,000 tokens or more) | Only for apps without skills, where the whole skill is loaded at once |

If you can set the temperature: 0 to 0.3. For Gemini 3 models, keep the default of 1.

## Import the skill

### Claude (claude.ai, desktop app)

1. Settings > Capabilities: turn on *Code execution and file creation*. On Team and
   Enterprise plans, an owner must allow code execution and skills for the organization.
2. Customize > Skills > **+** > *Create skill* > *Upload a skill*, and choose
   `checkmk-troubleshoot-auto-assist.zip`.
3. In a chat, type `/checkmk-troubleshoot-auto-assist`, or describe your Checkmk problem.

Without skills: create a Project, paste `system_prompt.md` into its instructions and add
`checkmk-troubleshoot-auto-assist.md` to its knowledge.

### ChatGPT

1. Open *Skills* (its place in the menu depends on your plan and app version).
2. *New skill* > upload `checkmk-troubleshoot-auto-assist.zip`.
3. In a chat, type `@` and choose the skill, or describe your Checkmk problem.

Without skills: create a Project or a custom GPT, paste `system_prompt.md` into its
instructions and add `checkmk-troubleshoot-auto-assist.md` as a file. In a custom GPT, turn
on web search.

### Gemini (web app, Mac app)

1. Unzip `checkmk-troubleshoot-auto-assist.zip`.
2. *Skills* > *Upload* > choose the folder `checkmk-troubleshoot-auto-assist`. Review it, then
   *Create*.
3. In a chat, type `/` and choose the skill, or describe your Checkmk problem.

### Other and self-hosted AI apps

- **Apps that support Agent Skills:** unzip `checkmk-troubleshoot-auto-assist.zip` into the
  app's skills folder.
- **Chat front ends** (Open WebUI, LibreChat, AnythingLLM, Copilot Studio, Le Chat and
  others): create an assistant with `system_prompt.md` as its instructions and
  `checkmk-troubleshoot-auto-assist.md` as its knowledge file. Some front ends read a
  knowledge file only in pieces, so a topic can be missed; if your model's context window
  allows, put both files into the instructions instead.
- **A local model** (Ollama, vLLM, llama.cpp): use `system_prompt.md` followed by
  `checkmk-troubleshoot-auto-assist.md` as the system prompt, about 45,000 tokens. Use a
  model with at least 64,000 tokens of context.

### Check that it works

Ask: "Which skill do you use for Checkmk requests?" The answer should name
`checkmk-troubleshoot-auto-assist`. If it does not, start your message with "Use the
checkmk-troubleshoot-auto-assist skill."

## Update

Download the zip of the newer tag and replace the skill: in Claude and ChatGPT, delete the
skill and upload the new zip; in Gemini, open the skill > *More* > *Replace skill*. In a
project or assistant, replace the two files.
