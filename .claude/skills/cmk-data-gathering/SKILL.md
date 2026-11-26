---
name: cmk-data-gathering
description: >-
  Decide WHICH concrete diagnostic artifact to request and produce the exact copy-paste
  instruction for it: agent output, SNMP walk, special-agent --debug / --vcrtrace, crash
  report, support diagnostics dump, notify.log / mkeventd.log / liveproxyd.log / web.log,
  HAR file, targeted screenshots, cmk-agent-ctl status, omd status / omd diff, targeted
  tar of a config directory, top/iostat snapshots, REST curl -v, update logs. Use on
  EVERY troubleshooting ticket, right after picking the category playbook, to fill
  data_needed with version- and platform-correct commands. Also use to check what the
  customer ALREADY provided or was already asked for, so nothing is requested twice.
---

# Data gathering — picking and phrasing the ask

A ticket almost never arrives with enough to troubleshoot. Title, description, version
and platform tell you *where* to look, not *what happened*. This skill turns "I need more
data" into one or two precise, correct, non-redundant asks.

Split of responsibilities:
- **cmk-diagnostics-request** owns the POLICY (dump yes/no, the 2-item limit).
- **THIS skill** owns the CATALOG (which artifact, exact command, exact path, per version
  and platform) and the SELECTION.
- **cmk-attachments** owns reading what is already attached.

## Reference files (read on demand, not by default)

- `references/catalog.md` — every recipe, keyed by ID. Read it to get the verbatim command
  for the IDs you selected. Never paraphrase a command from memory; copy it from here.
- `references/platform-notes.md` — version/edition/platform variance (2.2 → 2.5 path
  changes, Windows vs Linux, appliance, Docker, RAW vs commercial). Read whenever the
  customer's version is not 2.3/2.4 or the host is not Linux.
- `references/request-templates.md` — ready plain-text blocks for `reply_to_customer`.

---

## THE SELECTION ALGORITHM (run in this order)

### 1. Build the "already have" ledger — before choosing anything
Scan, in this order, and write down what each yields:
- `attachments` (screenshots, diagnostic_dumps, crash_reports, text files) — see cmk-attachments.
- `description` — customers often paste agent output, tracebacks or config inline.
- `conversation_thread` — on a follow-up (`triage_type` != "new"), every artifact already
  asked for is spent. **Never re-ask for a recipe ID already requested, even if the customer
  ignored it** — instead reference the earlier ask once ("we still need the SNMP walk
  requested on <date>") and spend your new asks on something else.

Rule: an artifact counts as PROVIDED if the ticket contains it in ANY form — attached file,
pasted text, or a screenshot that shows the same values. Partial counts as provided if it
answers the question you would have asked.

### 2. Is this even a data ticket?
- INFORMATIONAL / assessment (CVE impact, "is X supported", "which version has Y",
  licensing question, feature request) → request NOTHING. See cmk-cve-advisory.
- Answerable from docs/werks/knowledge → answer it. Rule 3 of the core prompt: never ask
  the customer for what you can look up.
- TROUBLESHOOTING with an unknown cause → continue.

### 3. Rank candidate recipes
Map the symptom to candidate IDs with the table below, then score each candidate:

| Factor | Prefer |
|---|---|
| Discriminating power | The artifact that splits the hypothesis space in half, not one that confirms what you already believe |
| Cost to the customer | One command output over a multi-step procedure; a procedure over a maintenance window |
| Risk | Read-only over anything that writes config, restarts a service, or raises a log level in production |
| Already-partly-there | An artifact the dump will NOT contain |

Then apply the hard limit: **at most 2 specific items in the first reply**, plus the
diagnostics dump (which does not count). Everything else goes into
`next_reply_strategy` as a branch: "if the walk shows X → ask for A; if not → ask for B".

### 4. Subtract what the diagnostics dump already delivers
Do NOT ask separately for: site log files, OMD config, global settings, hosts/folders
config, notification config, BI config, CMC config, licensing info, crash reports already
on the server, or a version/edition statement. The dump carries these. DO ask separately
for anything host-side (agent output, SNMP walk, Windows agent logs), anything produced by
a live reproduction (debug run, VCR trace, HAR), and anything needing a non-default dump
option (name the option instead of asking for a file).

### 5. Phrase it so it can be executed without thinking
Every `data_needed` entry is an ACTION with the exact command or the exact GUI path:
- Good: `Run as site user: cmk --debug -vvn myhost123`
- Good: `Screenshot: Setup > Agents > VM, cloud, container > VMware ESX via vSphere > [rule]`
- Bad: "agent output for the affected host"

Substitute the real host/service name from the ticket into the command — never leave
`<hostname>` in `reply_to_customer` if the ticket names the host. Prefix every command with
who runs it and where: *as site user on the Checkmk server*, *as root on the monitored
host*, *in an elevated PowerShell on the Windows host*.

### 6. Guard the customer
- Flag anything that writes: `cmk -II` rediscovers and changes config; raising a log level
  needs to be reverted; restarting a site interrupts monitoring. Say so in one clause.
- Flag sensitivity: VCR traces, HAR files and full diagnostics dumps can contain
  credentials, tokens and API payloads. Tell the customer they may redact secrets before
  attaching, and to attach to the ticket rather than paste into a public forum.
- Watch size: an SNMP walk of a large chassis or a raw agent output can be tens of MB.
  Ask for a gzipped file.
- Ask for a timestamp + timezone of the last occurrence whenever you request a log; without
  it the log is unsearchable. This is free — fold it into the same sentence, it does not
  consume one of the 2 items.

---

## SYMPTOM → RECIPE MAP

Read the full recipes in `references/catalog.md`. First ID listed is usually the best ask.

| Ticket category | Primary IDs | Fallback / next-reply IDs |
|---|---|---|
| agent connection / Check_MK CRIT / empty output | `AGENT-FETCH-SERVER`, `AGENT-CTL-STATUS` | `AGENT-PORT-TEST`, `AGENT-OUTPUT-LOCAL`, `AGENT-CTL-REGISTER-DEBUG` |
| Windows agent | `AGENT-OUTPUT-WINDOWS`, `AGENT-WIN-LOGS` | `AGENT-WIN-SHOWCONFIG`, `AGENT-CTL-STATUS` |
| agent updater / bakery deployment | `AGENT-UPDATER-STATE`, `AGENT-CTL-STATUS` | `BAKERY-LOG`, `DIAG-DUMP-OPTIONS` |
| agent plug-in / extension output wrong | `AGENT-PLUGIN-MANUAL`, `AGENT-FETCH-SERVER` | `AGENT-PLUGIN-CFG`, `AGENT-PLUGIN-TIMING` |
| log file monitoring | `LOGWATCH-STATE`, `AGENT-PLUGIN-MANUAL` | `AGENT-PLUGIN-CFG` |
| database plug-ins (Oracle/MSSQL/MySQL) | `AGENT-PLUGIN-MANUAL`, `AGENT-PLUGIN-CFG` | `AGENT-FETCH-SERVER` |
| SNMP | `SNMP-WALK`, `SNMP-DISCOVERY-DEBUG` | `SNMP-CLI-PROBE`, `SNMP-TRANSLATE` |
| special agent / cloud / virtualization | `SPECIAL-AGENT-CMD`, `SPECIAL-AGENT-DEBUG` | `VCR-TRACE`, `PIGGYBACK-DATA`, `RULE-SCREENSHOT` |
| piggyback hosts missing | `PIGGYBACK-DATA`, `SPECIAL-AGENT-DEBUG` | `DCD-LOG` |
| discovery / services missing | `DISCOVERY-DEBUG`, `AGENT-FETCH-SERVER` | `HOST-CONFIG-DUMP`, `RULE-SCREENSHOT` |
| rules not matching / host tags / labels | `HOST-CONFIG-DUMP`, `RULE-SCREENSHOT` | `WATO-CONFIG-TAR` |
| DCD / dynamic host management | `DCD-LOG`, `PIGGYBACK-DATA` | `HOST-CONFIG-DUMP` |
| notifications | `NOTIFY-LOG-FULL`, `NOTIFY-ANALYSE` | `MKNOTIFYD-LOG`, `NOTIFY-SPOOL` |
| event console / traps / syslog | `EC-LOG-DEBUG`, `EC-TEST-EVENT` | `EC-STATS`, `SITE-LOG-TAR` |
| crash / traceback / red error page | `CRASH-REPORT`, `CRASH-PAGE-SHOT` | `WEB-LOG`, `DIAG-DUMP-OPTIONS` |
| performance: slow GUI | `HAR-FILE`, `WEB-LOG` | `SELF-MON-GRAPHS`, `PROC-SNAPSHOT`, `LIVESTATUS-STATUS` |
| performance: core / high CPU / helpers | `SELF-MON-GRAPHS`, `PROC-SNAPSHOT` | `IO-SNAPSHOT`, `LIVESTATUS-STATUS`, `DIAG-DUMP-OPTIONS` |
| performance: slow activation / reload | `PROC-SNAPSHOT`, `SELF-MON-GRAPHS` | `WEB-LOG`, `OMD-DIFF` |
| RRD / graphs missing / disk | `RRD-INSPECT`, `SELF-MON-GRAPHS` | `DISK-SNAPSHOT`, `RRD-LOG` |
| GUI / dashboard / view broken | `CRASH-PAGE-SHOT`, `HAR-FILE` | `WEB-LOG`, `GUI-CONTEXT-SHOTS` |
| distributed / remote site down | `SITE-CONN-TEST`, `LIVEPROXY-LOG` | `SITES-MK`, `DIAG-DUMP` (per site) |
| update / upgrade broken | `UPDATE-LOG`, `MKP-LIST` | `OMD-DIFF`, `LOCAL-DIR-TAR`, `PRE-UPDATE-SHOT` |
| site won't start / omd errors | `OMD-STATUS`, `SITE-LOG-TAR` | `SYSTEM-JOURNAL`, `DISK-SNAPSHOT`, `OMD-DIFF` |
| "is my setup healthy / best practice" | `ANALYZE-CONFIG` | `DIAG-DUMP`, `SELF-MON-GRAPHS` |
| backup / restore | `BACKUP-JOB-SHOT`, `SITE-LOG-TAR` | `DISK-SNAPSHOT` |
| licensing / MKP | `MKP-LIST`, `LICENSE-SHOT` | `DIAG-DUMP-OPTIONS` |
| users / LDAP / SAML / login | `LDAP-DEBUG`, `AUTH-CONN-SHOT` | `WEB-LOG`, `HAR-FILE` |
| REST API / automation | `REST-CURL-VERBOSE`, `WEB-LOG` | `APACHE-LOG` |
| Livestatus / LQL | `LIVESTATUS-STATUS`, `LIVESTATUS-QUERY` | `LIVEPROXY-LOG` |
| BI / availability / reporting / prediction | `GUI-CONTEXT-SHOTS`, `WEB-LOG` | `DIAG-DUMP-OPTIONS`, `RRD-INSPECT` |
| HW/SW inventory | `INVENTORY-DEBUG`, `AGENT-PLUGIN-MANUAL` | `INVENTORY-FILES` |
| appliance (CMA) | `CMA-DUMP`, `CMA-LOGS` | `DIAG-DUMP` |
| integrations (Grafana / NagVis / InfluxDB) | `REST-CURL-VERBOSE`, `GUI-CONTEXT-SHOTS` | `WEB-LOG`, `HAR-FILE` |
| anything intermittent | `REPRO-WINDOW` (free, fold into another ask) | `REPRO-STEPS` |

If the symptom spans two rows, take the primary from the row that matches the *failing
component*, not the row that matches the customer's wording.

Two recipes apply to every row and never count against the 2-item limit:
`REPRO-WINDOW` (timestamp + timezone + host/service name, attached to any log request) and
`SCREENSHOT-SPEC` (how to phrase an image request so it comes back usable).

---

## WHAT GOOD LOOKS LIKE

Every request you emit should survive these four checks:
1. **Not already answered** by an attachment, the description, the thread, or a past ticket.
2. **Executable verbatim** — real hostname, real path, right platform, right version.
3. **Discriminating** — you can name, in one sentence, which two hypotheses it separates.
4. **Within budget** — ≤ 2 specific items, the rest deferred into `next_reply_strategy`.

If you cannot state check 3 for an item, drop it and pick another.
