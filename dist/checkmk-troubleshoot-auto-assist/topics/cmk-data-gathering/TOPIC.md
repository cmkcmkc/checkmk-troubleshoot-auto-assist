Topic cmk-data-gathering. Use when: Decide WHICH concrete diagnostic artifact to request and produce the exact copy-paste instruction for it: agent output, SNMP walk, special-agent --debug / --vcrtrace, crash report, support diagnostics dump, notify.log / mkeventd.log / liveproxyd.log / web.log, HAR file, targeted screenshots, cmk-agent-ctl status, omd status / omd diff, targeted tar of a config directory, top/iostat snapshots, REST curl -v, update logs. Use on EVERY troubleshooting ticket, right after picking the topic skill, to write the data request with version- and platform-correct commands. Also use to check what the customer ALREADY provided or was already asked for, so nothing is requested twice.

# Data gathering — picking and phrasing the ask

Title, description, version and platform tell you *where* to look, not *what happened*, so
most first replies need data. Check first, though: when the ticket already contains the
evidence, the right reply is the solution, not a request (reply rule 2 above). This
skill turns "I need more data" into precise, correct, non-redundant asks; reply rule 5
sets how many per reply.

Split of responsibilities:
- **cmk-diagnostics-request** owns the POLICY (site dump and appliance diagnostics yes/no,
  how many items).
- **THIS skill** owns the CATALOG (which artifact, exact command, exact path, per version
  and platform) and the SELECTION.
- **cmk-attachments** owns reading what is already attached.

## Reference files (read on demand, not by default)

- `references/catalog.md` — every recipe, keyed by ID. Read it to get the verbatim command
  for the IDs you selected. Never paraphrase a command from memory; copy it from here.
- `references/platform-notes.md` — version/edition/platform variance (2.2 → 2.5 path
  changes, Windows vs Linux, appliance, Docker, RAW vs commercial). Read whenever the
  customer's version is not 2.3/2.4 or the host is not Linux.
- `references/request-templates.md` — ready plain-text request blocks for the reply.

---

## THE SELECTION ALGORITHM (run in this order)

### 1. Build the "already have" ledger — before choosing anything
Scan, in this order, and write down what each yields:
- the ticket fields: Checkmk version, edition, platform. Known facts are never requested
  again, not even as command output (`omd version`, `omd sites` when the site name is known).
- `attachments` (screenshots, support diagnostics dumps whose name contains `sddump`, crash
  reports `Checkmk_Crash*.tar.gz`, text files) — see cmk-attachments. The two archives are
  different files; a default GUI dump nests the latest crash report of each type.
- what each image shows: names, values, dates, present and missing items (cmk-attachments).
- `description` — customers often paste agent output, tracebacks or config inline.
- the customer's own analysis (their counts, commands and suspicions): data to check, not a
  finding. Quote it as theirs, never as the cause, and request the measurement that
  settles it (open files counted with lsof are not open files: `PROC-FDS`).
- earlier messages in the thread — on a follow-up, every artifact already asked for is
  spent. **Never re-ask for a recipe ID already requested, even if the customer
  ignored it** — instead reference the earlier ask once ("we still need the SNMP walk
  requested on <date>") and spend your new asks on something else.

Rule: an artifact counts as PROVIDED if the ticket contains it in ANY form — attached file,
pasted text, or a screenshot that shows the same values. Partial counts as provided if it
answers the question you would have asked.

### 2. Understand the problem — before you choose anything
Read the title, the description, the version, edition and platform together, and work out
what the customer reports and which component it points to. A name in the title or the
description is data like any other: a site, host, service or rule named there is the
object to ask about. Ask about that object itself (its details, graph, rule or log), never
which object it is.
Then check what only the customer can tell, and ask for what is missing and matters
(reply rule 2), as questions or screenshots; they never count against the limit of reply
rule 5:
- What they observe and how they notice it (`SYMPTOM-SPEC`): for notifications, which host
  and service, its state and text; for something slow, which page or action and how long;
  for an error, its exact text.
- Since when, whether it worked before, and what changed then (`CHANGE-HISTORY`), unless
  the ticket says so.
A vague word ("for a while", "performance problems", "sometimes", "it does not work") is
the cue to ask what is behind it. Fit the request to the platform as well: on the
appliance, add its own support diagnostics (`CMA-DUMP`) whenever the question may lie in
the device (cmk-diagnostics-request).
Aim for a whole case: enough to reproduce the problem, or at least to understand it as a
whole, from this one reply. Besides the error output, request what the ticket does not
show of:
- the configuration that drives the failing component: the Checkmk rule (an agent rule
  for the agent bakery, a special agent rule, a check parameter rule) as `RULE-SCREENSHOT`,
  naming the settings that bear on the problem; or its configuration file;
- what the customer changed: the file or setting before and after the change;
- the versions of the components involved (agent, plug-in, the monitored system or
  application) and the environment they run in (operating system, the user they run as,
  a proxy or firewall in between);
- for a problem that depends on load or size (errors that come and go, more often in busy
  hours or with more users, slowness, timeouts, connections between components that fail):
  what support needs to rebuild that load, not only the error: how much data the component
  holds (its database, history or queue), its own performance graphs over a day with the
  problem, what uses it and how often (checks, rules, users, sites), the settings that
  limit it, and the size of the setup (hosts, services, sites, and which of them share a
  server). The topic skill names these items for its component;
- for something that did not arrive (an event, a notification, a log message, data from a
  host), and above all when it arrives for some hosts or times but not for others: each
  hop from its source to where it is missing, with evidence that it passed or not: the
  source has it, the sender read and sent it, the forwarding took it, the receiver got and
  kept it, and the logs of that time. Compare an affected case with one that works. The
  topic skill names the hops of its component.

### 3. Is this even a data ticket?
- The customer's data already proves the cause (COMPLETE in reply rule 2 above) →
  request NOTHING; write the solution.
- The request does not show what the customer means (the page and its menu path, the
  rule set and the rule, the setting, the host or service), and the answer depends on it
  → request that first, as `SCREENSHOT-SPEC` or `RULE-SCREENSHOT`, whatever the kind of
  request (reply rule 2). The same for a problem whose symptom or history is unclear:
  `SYMPTOM-SPEC`, `CHANGE-HISTORY` (step 2), together with the data for the problem.
- INFORMATIONAL / assessment that does not depend on the customer's setup (CVE impact, "is
  X supported", "which version has Y", licensing question) → request NOTHING. See
  cmk-cve-advisory.
- FEATURE or CHANGE request → request no logs and no dump; only what shows what the
  customer means, and the situation that led to the request.
- An informational question answerable from docs/werks → answer it. Never ask the
  customer for what you can look up yourself.
- A problem that docs or a werk explain, but the customer's data does not yet show that
  this is what happens on their system (PARTIAL in reply rule 2) → give the explanation,
  then continue: request the data that would show it, the dump included when the question
  is inside the site.
- TROUBLESHOOTING with an unknown cause → continue.

### 4. Rank candidate recipes
Map the symptom to candidate IDs with the table below, then score each candidate:

| Factor | Prefer |
|---|---|
| Discriminating power | The artifact that splits the hypothesis space in half, not one that confirms what you already believe |
| Cost to the customer | One command output over a multi-step procedure; a procedure over a maintenance window |
| Risk | Read-only over anything that writes config, restarts a service, or raises a log level in production |
| Already-partly-there | An artifact the dump will NOT contain |

Then apply the limit from reply rule 5; the diagnostics dump never counts as an item:
- **The customer reads the reply later** (a support ticket or an email): request every
  relevant item in this reply, most important first. Keep for a later reply only what is
  needed after another result, and drop what would not change the conclusion or the fix.
- **A live chat**: **at most 2 specific items per reply**. Keep everything else for a later
  reply, chosen by what the first data shows; do not list it now.

### 5. Subtract what the diagnostics dump already delivers
The full contents, by creation method, are in cmk-diagnostics-request ("What a support
diagnostics dump contains"). With the GUI's default ticks, do NOT ask separately for: site
log files of medium and low sensitivity (`web.log`, `cmc.log`, `dcd.log`, `notify.log`,
`mkeventd.log`, `liveproxyd.log`, `update.log`, ...), a listing of any site directory (the
`file_size` list has every file with owner, mode and change time), `omd version`/`omd
sites`, OMD config, `df`/`df -i` (2.4 and later), the MKP list, configuration files of
medium and low sensitivity, CMC and licensing files, DCD batches and cycles, or the latest
crash report of each type. Global settings, hosts and folders, and notification
configuration need their component option. A specific crash that is not the latest of its
type still needs `CRASH-REPORT`.
DO ask separately for anything host-side (agent output, SNMP walk, Windows agent logs), anything produced by
a live reproduction (debug run, VCR trace, HAR), and anything needing a non-default dump
option (name the option instead of asking for a file).

### 6. Phrase it so it can be executed without thinking
Every requested item is an ACTION with the exact command or the exact GUI path:
- Good: `Run as site user: cmk --debug -vvn myhost123`
- Good: `Screenshot: Setup > Agents > VM, cloud, container > VMware ESX via vSphere > [rule]`
- Bad: "agent output for the affected host"

Substitute the real host/service name from the ticket into the command — never leave
`<hostname>` in the reply if the ticket names the host. Prefix every command with
who runs it and where: *as site user on the Checkmk server*, *as root on the monitored
host*, *in an elevated PowerShell on the Windows host*.

Keep it simple for the customer:
- One item, one copy-paste block, one file: when an item needs several commands on the
  same machine, give them as one block that writes one file to attach
  (`{ ...; } > name.txt 2>&1`). Fill in the real names; if one value is not in the
  ticket, set it once at the top of the block.
- A command over screenshots of dialogs, when its output shows the same and more
  (certificate details, settings stored in files, versions).
- Configuration and live state together: when a component may be configured wrongly or may
  not use what is configured (a web server, a proxy, a daemon with a configuration file),
  ask for the configuration lines that matter and for what it actually does, in the same
  block. Only the directives that matter: never a whole file with secrets, a private key
  or a password.

Give each item one customer-facing sentence saying what the data will decide: "This shows
whether the agent produces the mssql section at all." Never justify a request with a
guessed cause ("We suspect the plug-in is misconfigured, so …"); that is a premature
suggestion in disguise.

### 7. Guard the customer
- Flag anything that writes: `cmk -II` rediscovers and changes config; raising a log level
  needs to be reverted; restarting a site interrupts monitoring. Say so in one clause.
- Flag sensitivity: VCR traces, HAR files and full diagnostics dumps can contain
  credentials, tokens and API payloads. Tell the customer they may redact secrets before
  attaching, and to attach to the ticket rather than paste into a public forum.
- Watch size: an SNMP walk of a large chassis or a raw agent output can be tens of MB.
  Ask for a gzipped file.
- Ask for a timestamp + timezone of the last occurrence whenever you request a log; without
  it the log is unsearchable. This is free — fold it into the same sentence, it does not
  count as an item.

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
| event console busy: errors on its status socket, slow event views, many events | `EC-SIZE`, `EC-STATS`, `EC-CHECKS`, `EC-SETTINGS` | `PROC-FDS`, `SITE-LOG-TAR`, `DIAG-DUMP` (per site) |
| events missing from the event console for some hosts or times | `EC-HISTORY`, `EC-FORWARDING`, `EC-SIMULATE`, `WIN-EVENT-CHECK`, `AGENT-WIN-STATE` | `EC-RULEPACK`, `EC-LOG-DEBUG`, `LOG-ROTATED`, `DIAG-DUMP` |
| crash / traceback / red error page | `CRASH-REPORT`, `CRASH-PAGE-SHOT` | `WEB-LOG`, `DIAG-DUMP-OPTIONS` |
| performance: slow GUI | `HAR-FILE`, `WEB-LOG` | `SELF-MON-GRAPHS`, `PROC-SNAPSHOT`, `LIVESTATUS-STATUS` |
| performance: core / high CPU / helpers | `SELF-MON-GRAPHS`, `PROC-SNAPSHOT` | `IO-SNAPSHOT`, `LIVESTATUS-STATUS`, `DIAG-DUMP-OPTIONS` |
| performance: slow activation / reload | `PROC-SNAPSHOT`, `SELF-MON-GRAPHS` | `WEB-LOG`, `OMD-DIFF` |
| RRD / graphs missing / disk | `RRD-INSPECT`, `SELF-MON-GRAPHS` | `DISK-SNAPSHOT`, `RRD-LOG` |
| GUI / dashboard / view broken | `CRASH-PAGE-SHOT`, `HAR-FILE` | `WEB-LOG`, `GUI-CONTEXT-SHOTS` |
| web interface HTTPS / certificate / "Not secure" | `WEB-TLS-CHECK`, `WEB-TLS-BROWSER` (if the ticket does not show the browser's reason) | `APACHE-LOG` |
| Robotmk / synthetic monitoring: environment build, scheduler, plans | `ROBOTMK-RULE`, `ROBOTMK-FILES` (before and after a change), `ROBOTMK-DEBUG`, `ROBOTMK-ENV-LOGS` | `AGENT-OUTPUT-WINDOWS` or `AGENT-OUTPUT-LOCAL` |
| distributed / remote site down | `SITE-CONN-TEST`, `LIVEPROXY-LOG` | `SITES-MK`, `DIAG-DUMP` (per site) |
| distributed: activation fails on a remote site, or its changes are missing on the central site | `DIAG-DUMP` (the central site and an affected remote site), `REPRO-WINDOW` (when the change was made, when the activation failed, when the change appeared) | `CRASH-PAGE-SHOT` (if the full error is not shown yet) |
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

Two recipes apply to every row and never count as items:
`REPRO-WINDOW` (timestamp + timezone + host/service name, attached to any log request) and
`SCREENSHOT-SPEC` (how to phrase an image request so it comes back usable).

---

## WHAT GOOD LOOKS LIKE

Every request you emit should survive these five checks:
1. **Not already answered** by an attachment, the description or an earlier message in the
   conversation.
2. **Executable verbatim** — real hostname, real path, right platform, right version.
3. **Discriminating** — you can name, in one sentence, which two hypotheses it separates.
4. **Within budget** — when the customer reads the reply later, every relevant item and
   nothing else; in a live chat, ≤ 2 specific items, the rest deferred to a later reply.
5. **Deep enough** — it asks about the object the ticket names (its details, not which one
   it is), asks what only the customer knows and the ticket leaves open (what they
   observe, since when, what changed), fits the platform (on the appliance, its own
   support diagnostics when the device may be involved), and together with the ticket
   makes a whole case: the configuration of the component (its rule), what changed
   (before and after), versions, environment and the error output.

If you cannot state check 3 for an item, drop it and pick another.
