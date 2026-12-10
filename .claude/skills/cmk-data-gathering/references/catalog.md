# Data-gathering recipe catalog

One recipe per artifact. Copy the command VERBATIM — do not reconstruct it from memory.
Substitute the real host / site / service name from the ticket before emitting.

Legend:
- **Runs as** — who executes it and where. Always state this in the reply.
- **Proves** — the hypotheses it separates. If you cannot use this line, do not ask for it.
- **Risk** — `read-only` | `writes` (changes config/state) | `impact` (interrupts monitoring).
- **Sensitive** — may contain credentials/PII; tell the customer they may redact.
- Version-dependent paths are marked; cross-check `platform-notes.md`.

---

## A. Baseline / whole-site

### DIAG-DUMP — support diagnostics dump
Runs as: customer, in the GUI. Risk: read-only. Sensitive: yes.
Proves: environment, versions, site logs, config, every site file with owner, mode and
change time, the latest crash report of each type — see "What a dump contains" in
cmk-diagnostics-request. Recipes below marked "In a default dump" are not
requested separately when a dump is attached or requested.
File: `sddump_<uuid>.tar.gz` (customers may rename it; match `sddump` anywhere in the name).
GUI: `Setup > Maintenance > Support diagnostics`, tick the defaults, Create dump, download.
CLI equivalent (site user): `cmk --create-diagnostics-dump`
Wording and the docs link live in `cmk-diagnostics-request` — follow that skill's policy.
Distributed: one dump PER affected site.

### DIAG-DUMP-OPTIONS — dump with a non-default option
Runs as: customer, in the GUI. Risk: read-only. Sensitive: yes.
Proves: the specific area the default dump omits. Ask for the OPTION, never a second dump
"to be safe". Name exactly one:
- `Local files and MKPs` → custom checks, MKP conflicts, "worked before the update"
- `Performance Graphs of Checkmk Server` (commercial editions) → site performance tickets
- `CMC (Checkmk Microcore)` → core/helper/scheduling tickets
- `Notifications` → notification-rule tickets
- `Business Intelligence` → BI aggregation tickets
- `Licensing information` → licensing tickets
- `Hosts and Folders`, `Global Settings` → rule/config-matching tickets
- `Crash Reports` is ticked by default; on the command line it needs `--checkmk-crashes`
CLI flags: `--local-files`, `--omd-config`, `--checkmk-overview HOST`, `--checkmk-crashes`,
`--checkmk-config-files FILE,FILE…`, `--checkmk-log-files FILE,FILE…`,
`--performance-graphs HOST`
Example: `cmk --create-diagnostics-dump --local-files --omd-config --performance-graphs`
Note the sensitivity sub-options (`Pack only Low sensitivity files`, `Pack only Medium and
Low sensitivity files`) — if the customer refused a dump on data-protection grounds, offer
these instead of dropping the request.

### OMD-STATUS — site state and versions
Runs as: site user. Risk: read-only.
Proves: a stopped service vs a misbehaving one; version/edition mismatch across sites.
```
omd status --bare
```
Add `omd version` / `omd sites` only when the version or the site name is NOT already known
from the ticket. In a default dump: versions, sites and daemon states (Checkmk Overview,
if the server is inventoried).
On a distributed setup run it on the central site AND the affected remote site.

### OMD-DIFF — local modifications vs the version skeleton
Runs as: site user. Risk: read-only.
Proves: "it broke after the update" caused by a hand-edited file that was not merged.
```
omd diff
```
Add `omd config show` when the question is about ports, core, or enabled site services.

### ANALYZE-CONFIG — built-in configuration analysis
Runs as: customer, in the GUI. Risk: read-only.
Proves: known-bad settings (helper counts, livestatus connections, encryption, deprecated
plug-ins) without any file transfer — cheapest possible ask.
GUI: `Setup > Maintenance > Analyze configuration` — screenshot the WARN/CRIT rows only.

### SITE-LOG-TAR — manual archive of the site logs
Runs as: site user. Risk: read-only. Sensitive: moderate. Size: can be large.
Proves: anything the dump would show — use ONLY when the dump cannot be created (site
won't start, dump errors out).
```
tar czf /tmp/site-logs-$(date +%F).tar.gz -C ~ var/log
```
Ask for the dump's error message too when the dump itself failed.

### LOG-ROTATED — site logs older than the dump holds
Runs as: site user. Risk: read-only.
Proves: what a component logged at a time the dump no longer covers.
A default dump takes only log files ending in `.log`, `.1` or `.state`: each log and its
first rotation. The site rotates its logs daily by default; `mkeventd.log` moves to
`~/var/log/mkeventd/` and is compressed from the second rotation on, so a dump holds about
its last one to two days (Checkmk source). Check that the log in an attached dump reaches
back to the problem; for an older time, ask for the rotated files:
```
tar czf /tmp/mkeventd-logs.tar.gz -C ~/var/log mkeventd.log mkeventd
```
For another log, use its name and rotation directory as the dump's file list shows them.

### SYSTEM-JOURNAL — OS-level service failure
Runs as: root on the Checkmk server. Risk: read-only.
Proves: site start failures, OOM kills, systemd unit errors — invisible from inside the site.
```
journalctl -u omd --since "2 hours ago" --no-pager | tail -100
dmesg -T | tail -50
```

### DISK-SNAPSHOT — space and inodes
Runs as: root on the Checkmk server. Risk: read-only.
Proves: "no space left on device", RRD write failures, failed activations, failed backups.
```
df -h
df -i
du -sh ~/var/check_mk/rrd ~/var/log ~/var/check_mk/core 2>/dev/null
```

### PROC-SNAPSHOT — CPU / memory at the moment of the problem
Runs as: root on the Checkmk server, WHILE the problem is happening. Risk: read-only.
Proves: which process burns the CPU (cmc vs apache vs fetcher vs rrdcached vs a plug-in).
```
top -b -n 1 -o %CPU | head -40
ps -eo pid,ppid,user,pcpu,pmem,etime,cmd --sort=-pcpu | head -30
free -m
uptime
```
Always pair with the exact timestamp + timezone (see `REPRO-WINDOW`).

### PROC-FDS — open files of one process
Runs as: root on the Checkmk server. Risk: read-only. Replace SITE, and cmc with the
process in question.
Proves: how many files the process holds open now, and its own limit.
```
ls /proc/$(pgrep -o -u SITE -x cmc)/fd | wc -l
grep 'open files' /proc/$(pgrep -o -u SITE -x cmc)/limits
```
For the Event Console, put its process ID in place of `$(pgrep ...)`: it is in
`/omd/sites/SITE/tmp/run/mkeventd/pid`.
A count from lsof without `-p` is not this number: lsof lists every open file once per
thread of a process, plus its memory-mapped files, so for a process with many threads, such
as cmc, its line count is many times the number of open files. Never quote it as one. The
system-wide maximum (the FDs line in htop, /proc/sys/fs/file-max) is not the process's
limit.

### IO-SNAPSHOT — disk saturation
Runs as: root on the Checkmk server, during the problem. Risk: read-only.
Proves: RRD/IO bottleneck vs CPU bottleneck.
```
iostat -x 5 3
vmstat 5 5
```

---

## B. Agent — server side

### AGENT-FETCH-SERVER — what the site actually receives
Runs as: site user. Risk: read-only. Size: large for big hosts — gzip it.
Proves: agent reachable and returning sections vs check-side processing problem.
```
cmk -d myhost123 > /tmp/agent-myhost123.txt 2>&1
gzip /tmp/agent-myhost123.txt
```
With processing and full errors (this is the one to ask for when the Check_MK service is
CRIT/UNKNOWN):
```
cmk --debug -vvn myhost123
```
`-d` = raw agent output, no processing. `-vvn` = fetch + check, verbose, no core submission.
Not for a host whose agent sends log files or Windows event logs to logwatch or the Event
Console: a fetch from the Checkmk server takes the new messages, which then reach neither
(User Guide, monitoring_logfiles.html: the "Retention period" of the agent rule "Text log
files" prevents this for log files, werk 14451). For such a host, take the agent output on
the host itself (`AGENT-OUTPUT-WINDOWS`, `AGENT-OUTPUT-LOCAL`).

### SPECIAL-AGENT-CMD — how the host is actually fetched
Runs as: site user. Risk: read-only.
Proves: which datasource the host uses and with which parameters; catches "the rule does
not apply to this host" in one line.
```
cmk -D myhost123 | head -20
```
Look for `Type of agent:` — `Program:` means a special agent / datasource program.

### HOST-CONFIG-DUMP — effective configuration of one host
Runs as: site user. Risk: read-only.
Proves: which tags, labels, check parameters and rules actually resolved for this host —
the answer to almost every "my rule does not match" ticket.
```
cmk -D myhost123
```

### DISCOVERY-DEBUG — why a service is not found
Runs as: site user. Risk: read-only (`-I` alone does not activate anything; `-II` DOES
rediscover and change the configuration — do not ask for `-II` casually).
```
cmk --debug -vvI myhost123
```

### INVENTORY-DEBUG / INVENTORY-FILES — HW/SW inventory
Runs as: site user. Risk: read-only.
Proves: inventory plug-in missing on the host vs inventory data discarded on the server.
```
cmk --debug -vvn myhost123
ls -la ~/var/check_mk/inventory/myhost123*
```
Check the `Check_MK HW/SW Inventory` service state first; the plug-in interval defaults to
14400 s, so "missing right after deployment" is often just timing.

---

## C. Agent — host side

### AGENT-CTL-STATUS — registration and TLS state (2.1+)
Runs as: root on the monitored Linux host / elevated PowerShell on Windows. Risk: read-only.
Proves: unregistered / expired / duplicate registration vs network problem.
```
cmk-agent-ctl status --json
```
Windows:
```
& "C:\Program Files (x86)\checkmk\service\cmk-agent-ctl.exe" status --json
```

### AGENT-OUTPUT-LOCAL — agent output taken on the host itself
Runs as: root on the monitored host. Risk: read-only. Size: large — gzip.
Proves: agent produces data locally → the problem is transport/registration, not the agent.
Linux, as the monitoring path really runs it (2.1+):
```
cmk-agent-ctl dump > /tmp/agent-dump.txt 2>&1
```
Plain agent script, with STDERR and executed shell commands (2.0 and older, or when the
controller is not installed):
```
check_mk_agent -d > /tmp/agent-debug.txt 2>&1
```

### AGENT-PORT-TEST — is anything listening / reachable
Runs as: root on the monitored host, then from the Checkmk server. Risk: read-only.
Proves: firewall/socket problem vs agent problem.
On the host:
```
ss -tulpn | grep 6556
systemctl status check-mk-agent.socket cmk-agent-ctl-daemon
```
From the Checkmk server:
```
echo | nc 10.76.23.189 6556
```
A response of `16` means the TLS handshake started — the port is fine.

### AGENT-CTL-REGISTER-DEBUG — registration failures
Runs as: root on the monitored host. Risk: writes (creates a registration). Sensitive: yes
(contains a user/password on the command line — tell the customer to redact).
```
cmk-agent-ctl -vv register --hostname myhost123 --server mycmkserver --site mysite --user agent_registration --password 'PASSWORD'
```

### AGENT-OUTPUT-WINDOWS — Windows agent output
Runs as: elevated PowerShell on the Windows host. Risk: read-only.
```
& "C:\Program Files (x86)\checkmk\service\cmk-agent-ctl.exe" dump | Out-File -Encoding utf8 C:\Temp\agent-dump.txt
```

### AGENT-WIN-SHOWCONFIG — effective Windows agent configuration
Runs as: elevated PowerShell. Risk: read-only.
Proves: which of the three YAML layers actually won (default / bakery / user).
```
& "C:\Program Files (x86)\checkmk\service\check_mk_agent.exe" showconfig ps
```
Config layers, in precedence order:
`C:\Program Files (x86)\checkmk\service\check_mk.yml` (read-only default) →
`C:\ProgramData\checkmk\agent\bakery\check_mk.bakery.yml` →
`C:\ProgramData\checkmk\agent\check_mk.user.yml`

### AGENT-WIN-LOGS — Windows agent logs
Runs as: customer on the Windows host. Risk: read-only.
Path: `C:\ProgramData\checkmk\agent\log\` — `check_mk.log` is the live one.
Ask them to zip the whole `log` directory; services involved: `check_mk_agent`,
`cmk-agent-ctl-daemon`.

### AGENT-WIN-STATE — what the Windows agent has read and sent
Runs as: customer on the Windows host. Risk: read-only.
Proves: for each event log, the number of the last record the agent has sent, and what the
agent logged around the time. The agent keeps that number in state files `eventstate*.txt`
(one line `<log>|<record number>` per event log; one file per caller, so a test run on the
host does not change the Checkmk server's file) and sends only records with a higher
number. Without a stored number (a new caller, or a file left empty or damaged), it starts
at the end of the log and sends no older record (Checkmk source, Windows agent). The zip
keeps the files' times.
```
Compress-Archive -Path C:\ProgramData\checkmk\agent\log, C:\ProgramData\checkmk\agent\state -DestinationPath C:\Temp\checkmk-agent-log-state.zip
```
Not the whole agent directory: it holds the agent controller's registration with its keys
(`registered_connections.json`).

### WIN-EVENT-CHECK — is the event in the Windows event log
Runs as: elevated PowerShell on the Windows host. Risk: read-only.
Proves: that the event exists on the host, with its time and record number, and which
records came before and after it (record numbers next to `AGENT-WIN-STATE`).
```
Get-WinEvent -FilterHashtable @{LogName='System'; Id=41} -MaxEvents 5 | Format-List TimeCreated, Id, RecordId, ProviderName, LevelDisplayName | Out-File -Encoding utf8 C:\Temp\event-check.txt
Get-WinEvent -FilterHashtable @{LogName='System'; StartTime=[datetime]'YYYY-MM-DD HH:MM'; EndTime=[datetime]'YYYY-MM-DD HH:MM'} | Sort-Object RecordId | Format-Table -AutoSize TimeCreated, RecordId, Id, ProviderName | Out-File -Encoding utf8 -Width 300 C:\Temp\event-window.txt
```
Fill in the log, the event ID and a window around the problem in the host's local time.

### AGENT-PLUGIN-MANUAL — run one plug-in by hand
Runs as: root on the monitored host. Risk: read-only (for read-only plug-ins).
Proves: plug-in crash / missing dependency / permission problem vs Checkmk-side parsing.
```
/usr/lib/check_mk_agent/plugins/mk_oracle
```
Prefix the run with the same environment the agent uses if the plug-in reads a config file;
ask for STDERR too:
```
/usr/lib/check_mk_agent/plugins/PLUGINNAME > /tmp/plugin-out.txt 2>&1
```
Windows plug-in directory: `C:\ProgramData\checkmk\agent\plugins`

### AGENT-PLUGIN-CFG — plug-in configuration files
Runs as: root on the monitored host. Risk: read-only. Sensitive: yes (DB credentials).
Linux: `/etc/check_mk/` (e.g. `mk_oracle.cfg`, `mssql.ini`, `logwatch.cfg`)
Windows: `C:\ProgramData\checkmk\agent\config\`
Ask for the file with secrets redacted.

### AGENT-PLUGIN-TIMING — plug-in makes the agent slow / time out
Runs as: root on the monitored host. Risk: read-only.
```
time /usr/lib/check_mk_agent/plugins/PLUGINNAME > /dev/null
```
Compare against the fetcher timeout; a plug-in slower than the timeout truncates the whole
agent output, which looks like "random sections missing".

### LOGWATCH-STATE — log file monitoring
Runs as: root on the monitored host. Risk: read-only.
Proves: logwatch already consumed the lines (state file) vs pattern not matching.
Plug-in on the server: `~/share/check_mk/agents/plugins/mk_logwatch.py`
Config: Linux `/etc/check_mk/logwatch.cfg` · Windows `C:\ProgramData\checkmk\agent\config\logwatch.cfg`
Example config on the server: `~/share/check_mk/agents/cfg_examples/logwatch.cfg`
State: Linux `/var/lib/check_mk_agent/logwatch.state.*` and `/var/lib/check_mk_agent/logwatch-batches/`
Windows `C:\ProgramData\checkmk\agent\state\` and `…\state\logwatch-batches\`

### AGENT-UPDATER-STATE / BAKERY-LOG — automatic agent updates
Runs as: root on the monitored host / site user on the server. Risk: read-only.
Proves: updater cannot reach the site, certificate/TLS mismatch, or the bake failed.
On the host, the updater's own state is reported by the `Check_MK Agent` service — ask for
that service's full output first (a screenshot of the service detail page is enough).
On the server, ask for the bakery/agent-updater area via `DIAG-DUMP-OPTIONS`
(`Local files and MKPs` + `Checkmk Log files`).

### ROBOTMK-RULE — the Robotmk scheduler rule (Checkmk Synthetic Monitoring)
Runs as: customer, in the GUI. Risk: read-only. Sensitive: may hold secret environment
variables and passwords — tell them to blur or remove them.
`Setup > Agent rules > Robotmk scheduler (Windows)` or `Robotmk scheduler (Linux)`, the
rule for the test host, as a screenshot of the whole rule (`RULE-SCREENSHOT`).
For a failing environment build, name the settings that must be visible: under Automated
environment setup (via RCC) the robot.yaml path and the time limit for building the
environment; RCC profile configuration (proxy servers, hosts to exclude); Execute plan as
a specific user; Base directory of suites and the plan's relative path to the suite.

### ROBOTMK-FILES — robot.yaml and conda.yaml
Runs as: customer, on the test host. Risk: read-only.
The robot.yaml the rule points to and the conda.yaml it references (RCC builds the
Python environment from conda.yaml, and rebuilds it only when conda.yaml changes). If
the customer changed one, the version before the change too: the difference is what we
reproduce.

### ROBOTMK-DEBUG — the scheduler run by hand, verbose
Runs as: administrator (Windows) or root (Linux) on the test host. Risk: stops the
scheduler service until it is started again; set a scheduled downtime for the host first.
User Guide, "Checkmk Synthetic Monitoring with Robotmk (CSM)", section "Log inspection":
https://docs.checkmk.com/latest/en/robotmk_mm.html
Windows: stop the scheduler in the Task Manager, then in an elevated PowerShell:
```
& "C:\ProgramData\checkmk\agent\bin\robotmk_scheduler.exe" -vv "C:\ProgramData\checkmk\agent\config\robotmk.json" 2>&1 | Out-File -Encoding utf8 C:\Temp\robotmk_debug.txt
```
Linux:
```
systemctl stop robotmk-scheduler-daemon.service
/usr/lib/check_mk_agent/robotmk/robotmk_scheduler -vv /etc/check_mk/robotmk.json > /tmp/robotmk_debug.txt 2>&1
```
The manual run executes the whole configuration, like the service. If it keeps running,
stop it with Ctrl+C once the environment build has failed, then start the service again
(Windows: Task Manager; Linux: `systemctl start robotmk-scheduler-daemon.service`).
From 2.5.0, `--plan APPLICATION_BOT` before the configuration file runs one plan once.

### ROBOTMK-ENV-LOGS — environment build logs
Runs as: administrator (Windows) or root (Linux) on the test host. Risk: read-only.
Proves: which step of the environment build fails (a download blocked by a proxy, a
dependency that does not resolve, a post-install script in conda.yaml, the time limit).
Paths from the User Guide, "Files and directories". Windows, one archive, plus the
scheduler's log `C:\ProgramData\checkmk\agent\logs\robotmk_scheduler_rCURRENT.log`:
```
Compress-Archive -Path C:\ProgramData\checkmk\agent\robotmk_output\working\environment_building, C:\ProgramData\checkmk\agent\robotmk_output\working\rcc_setup -DestinationPath C:\Temp\robotmk_env.zip
```
Linux (the scheduler logs to the journal, not to its own file):
```
journalctl -xu robotmk-scheduler-daemon.service --since "-2d" > /tmp/robotmk_journal.txt 2>&1
tar czf /tmp/robotmk_env.tar.gz -C /var/lib/check_mk_agent/robotmk/scheduler environment_building rcc_setup -C /tmp robotmk_journal.txt
```

---

## D. SNMP

### SNMP-WALK — the walk
Runs as: customer in the GUI, or site user. Risk: read-only. Size: large — gzip.
Proves: the device does/doesn't expose the OIDs the check needs.
GUI: `Monitor > All hosts > [host] > Check_MK service > hamburger menu > Download SNMP walk`
CLI:
```
cmk -v --snmpwalk myswitch123
```
Result lands in `~/var/check_mk/snmpwalks/myswitch123`.

### SNMP-DISCOVERY-DEBUG — why no services were found
Runs as: site user. Risk: read-only.
```
cmk --debug -vvI myswitch123
```

### SNMP-CLI-PROBE — credentials and reachability outside Checkmk
Runs as: site user on the Checkmk server. Risk: read-only. Sensitive: community string.
Proves: SNMP itself is broken (ACL, community, v3 auth) vs Checkmk config is wrong.
```
snmpwalk -v2c -c COMMUNITY 10.1.2.3 .1.3.6.1.2.1.1
snmpwalk -v3 -l authPriv -u USER -a SHA -A 'AUTHPASS' -x AES -X 'PRIVPASS' 10.1.2.3 .1.3.6.1.2.1.1
```
Ask them to redact the community/passwords.

### SNMP-TRANSLATE — make a walk readable
Runs as: site user. Risk: read-only.
```
cmk --snmptranslate myswitch123
```
Useful when the customer sends a numeric walk and the check expects a vendor MIB.

---

## E. Special agents / cloud / virtualization

### SPECIAL-AGENT-DEBUG — run the datasource program by hand
Runs as: site user. Risk: read-only. Sensitive: YES — the command line contains API
credentials and the output contains API payloads.
Proves: API-side error (auth, permissions, throttling, TLS) vs Checkmk parsing.
Step 1 — get the exact command:
```
cmk -D myhost123 | grep -A2 "Type of agent"
```
Step 2 — run that command manually, appending `--debug --verbose`, capturing everything:
```
/omd/sites/mysite/share/check_mk/agents/special/agent_aws … --debug --verbose &> /omd/sites/mysite/tmp/debug/debug.txt
```
If `cmk -D` shows `Program stdin:`, pipe that content in:
```
echo '<stdin content>' | <program command> --debug --verbose &> /tmp/debug.txt
```

### VCR-TRACE — recorded API conversation
Runs as: site user. Risk: read-only. Sensitive: YES — contains full API responses; the
customer must review/redact before attaching.
Proves: exactly which API call fails or returns unexpected data. This is THE artifact for
AWS/Azure/GCP/VMware "no data / partial data / permission" tickets.
Append `--vcrtrace TRACEFILE` to the manual run:
```
… --debug --verbose --vcrtrace /omd/sites/mysite/tmp/debug/vcrtrace.txt &> /omd/sites/mysite/tmp/debug/debug.txt
```
Trace directory by version:
- 2.2.0p42 – 2.4.0p22: `/omd/sites/mysite/tmp/debug/`
- 2.5.0 and newer: `/omd/sites/mysite/tmp/check_mk/debug/`
Collect BOTH `debug.txt` and `vcrtrace.txt`.

### PIGGYBACK-DATA — piggyback host mapping
Runs as: site user. Risk: read-only.
Proves: the source host emits piggyback data under a name that does not match a configured
host — the cause of most "VMs/pods not appearing" tickets.
```
ls -la ~/tmp/check_mk/piggyback/
ls -la ~/tmp/check_mk/piggyback/EXPECTED_HOSTNAME/
```

### RULE-SCREENSHOT — the rule as configured
Runs as: customer, in the GUI. Risk: read-only. Sensitive: may show secrets — tell them to
blur credential fields.
Ask with the FULL navigation path, e.g.
`Setup > Agents > VM, cloud, container > VMware ESX via vSphere > [the rule for this host]`
Ask for the whole rule page including the conditions section, not a crop. This holds for
every rule that configures the failing component, agent rules for the agent bakery
included: name the settings that bear on the problem, so the customer opens them and they
are visible.

---

## F. Notifications

### NOTIFY-LOG-FULL — the notification log at maximum verbosity
Runs as: customer (setting) + site user (file). Risk: writes (log level change — tell them
to set it back afterwards; it is verbose).
Proves: rule matched / did not match, and what the plug-in returned.
1. `Setup > General > Global settings > Notifications > Notification log level` →
   `Full dump of all variables and command`
2. Reproduce the alert (or wait for the next one) — note the exact time + timezone
3. Collect `~/var/log/notify.log`
4. Set the log level back to default
For CMC-side "why was no notification triggered at all":
`Global settings > Monitoring Core > Logging of the notification mechanics` → then `~/var/log/cmc.log`

### NOTIFY-ANALYSE — replay without touching production
Runs as: customer, in the GUI. Risk: read-only (the replay re-sends a test notification).
Proves: which rule chain a real event took — often enough on its own, no log needed.
GUI: `Setup > Analyze recent notifications` — screenshot the rule-matching table for the
failed notification (green/grey indicators) and the notification context.

### MKNOTIFYD-LOG — notification spooler (distributed / forwarded notifications)
Runs as: site user. Risk: read-only.
Files: `~/var/log/mknotifyd.log` and `~/var/log/mknotifyd.state` (state refreshes every 20 s).
Default spooler port: 6555.

### NOTIFY-SPOOL — stuck notifications
Runs as: site user. Risk: read-only.
```
ls -la ~/var/check_mk/notify/spool/ ~/var/check_mk/notify/deferred/ ~/var/check_mk/notify/corrupted/
```
Anything in `deferred/` or `corrupted/` names the failing step directly. `backlog.mk` in
`~/var/check_mk/notify/` holds the recent notification context.

---

## G. Event Console

### EC-LOG-DEBUG — what the Event Console received and why no rule matched
Runs as: customer (settings) + site user (files). Risk: writes (very verbose: only for the
reproduction, then revert).
Ask first whether the customer can reproduce the problem, for example on a test host.
1. `Setup > Events > Event Console > Settings`: `Debug rule execution` = on; `Log level` >
   `Processing of incoming events` = `Debug`; to see whether a message arrived at all,
   `Syslog-like message logging` = on (every incoming message goes to the directory
   `~/var/mkeventd/messages/`).
2. Reproduce, note the date, time and timezone.
3. Collect `~/var/log/mkeventd.log` and, with message logging, `~/var/mkeventd/messages/`.
4. Turn the settings off again: "Debug rule execution" "should never be used in productive
   operation" (its help text).

### EC-TEST-EVENT — inject a known message
Runs as: site user (pipe) or from the sending host (syslog). Risk: writes (creates an event).
Proves: the EC receives and processes messages → the problem is upstream (network/device).
```
echo 'Your test message' > ~/tmp/run/mkeventd/events
```
From another host over syslog:
```
echo '<78>test message from support' | nc -w 0 -u CHECKMK_SERVER 514
```
Also available: the rule-pack simulator (`EC-SIMULATE`), which tests matching against a
sample message without creating an event.

### EC-SIMULATE — would the rules match this message
Runs as: customer, in the GUI. Risk: read-only with `Try out`; `Generate event` creates an
event.
Proves: which rule matches the message exactly as the Event Console receives it, for the
affected host and site, independent of the sender.
`Setup > Events > Event Console > [rule pack]`, section `Event simulator`: the message as
`Message text` (copy it from the details of the same event of a host where it arrived,
`EC-HISTORY`), the affected host as `Host lookup element`, the receiving site under
`Simulate for site`, then `Try out`: a screenshot of the whole window with the result.
The Windows agent writes each event as `<qualifiers>.<event ID> <source> <message>` after
the time (Checkmk source), so event 41 of Microsoft-Windows-Kernel-Power reads
`0.41 Microsoft-Windows-Kernel-Power ...` when its qualifiers are 0.

### EC-HISTORY — what the Event Console recorded for a host
Runs as: customer, in the GUI. Risk: read-only.
Proves: which events the Event Console created from the host around the time, with their
text, host name and application as it received them.
`Monitor > Event Console > Recent event history`, filtered to the host and to a time range
that includes the problem (the view shows the last 24 hours by default): a screenshot of
the whole window. For comparison the same for a host where the event arrived, with the
details of that event. Messages that no rule turned into an event are discarded and not
logged (User Guide, ec.html): for those, `EC-LOG-DEBUG`.
User Guide: ec.html, "How the archive functions".

### EC-FORWARDING — agent messages on their way to the Event Console
Runs as: customer, in the GUI. Risk: read-only.
Proves: whether the site forwards the host's log messages, to which Event Console, and
whether forwarding failed at that time.
- A screenshot of the rule `Logwatch Event Console Forwarding` that applies to the host
  (search for its name in the Setup menu), with its conditions and forwarding method.
- The host's service `Log Forwarding`: a screenshot, and its graph and service history
  over the time of the problem. The service exists only after a service discovery since
  the rule was saved. It is WARN on "Spooled N messages", CRIT on "Dropped N messages" and
  on "Failed to forward messages (...). Lost N messages.", and graphs the messages it
  forwarded per check (Checkmk source).
User Guide: ec.html, "Monitoring log files": remote sites without their own Event Console
forward to the central site over syslog, UDP by default.

### EC-RULEPACK — the rule pack as a file
Runs as: customer, in the GUI (commercial editions). Risk: writes: the rule pack becomes
part of an extension package on the site, and its ID and title can no longer be changed
while it is exported.
Proves: every rule of the pack with all its settings, which screenshots show only in part.
1. `Setup > Events > Event Console`: on the rule pack, the icon `Make this rule pack
   available in the Extension Packages module`.
2. `Setup > Maintenance > Extension packages > Create package`: include the rule pack.
3. Download the package from that page and attach it.
Offer it as the alternative to screenshots of each rule (`RULE-SCREENSHOT`).

### EC-STATS — throughput and load over time
Runs as: customer, in the GUI. Risk: read-only.
Proves: how busy the Event Console is, and whether it was busier when the problem occurred.
- Screenshots of the graphs of the service `OMD <site> Event Console` (on the Checkmk
  server's own host) over a day that contains the problem: incoming and dropped messages,
  client connects, average request response time, current events, rule efficiency.
- A screenshot of the sidebar snap-in `Event console performance` while the problem occurs:
  received messages, client connects, time per client request, processing time per
  message, overflows (averages over about the last minute).
Ask for both, also when you request a dump: the snap-in shows only the last minute, the
graphs show the day.
User Guide: ec.html, "Measuring the performance" and "Measuring performance over time".

### EC-SIZE — how much the Event Console holds
Runs as: site user. Risk: read-only.
Proves: the size of the event history (its folder and its database file) and of the
current events, which the Event Console reads, rewrites and cleans up while it works.
```
du -sh ~/var/mkeventd/history ~/var/mkeventd/history/history.sqlite ~/var/mkeventd/status
```
Before Checkmk 2.4, leave out `history.sqlite`: the history is then only text files.
Ask for it also when you request a dump: the dump's file_size list has the size of each
file, but support needs these sizes in the ticket.
From Checkmk 2.4 on, the history is one SQLite database, `history.sqlite` (werks 17756 and
18206); before 2.4, one text file per day. User Guide, ec.html "The count of current
events": a status file over about 50 MB, or more than about 5,000 current events, slows the
Event Console down.

### EC-CHECKS — what reads the Event Console
Runs as: site user (the count) and customer (GUI). Risk: read-only.
Proves: how many connections the Event Console gets from checks: each service of the rule
set `Check event state in Event Console` (named `Events` or `Events <item>`) connects to it
on every check.
```
lq "GET services\nFilter: check_command ~ mkevents\nStats: state >= 0"
```
Add a screenshot of that rule set with its rules (search for its name in the Setup menu),
the check interval of these services if it was changed, and how many people work in the
Event Console views at the same time.

### EC-SETTINGS — the Event Console's settings and rule packs
Runs as: site user (settings), customer in the GUI (rule packs). Risk: read-only.
Proves: which settings of the Event Console differ from the defaults, among them the limits
on current events, the history lifetime and housekeeping, the queue of the status socket
and the log levels; and how many rules each message may pass.
```
cat ~/etc/check_mk/mkeventd.d/wato/global.mk
```
A default dump contains this file (configuration files of medium sensitivity): when you
request a dump, name it in the dump item instead of asking for it. The rules file,
~/etc/check_mk/mkeventd.d/wato/rules.mk, is of high sensitivity and not in a default dump:
ask for a screenshot of Setup > Events > Event Console (the page "Event Console rule
packs"), whose table shows the number of rules and the hits of each rule pack.
User Guide, ec.html "Files and directories": global.mk holds the global settings of the
Event Console, rules.mk the rule packs and rules.

---

## H. Crashes

### CRASH-REPORT — the crash report file
Runs as: customer, in the GUI. Risk: read-only. Sensitive: yes (contains config context).
Proves: the exact traceback, the check parameters and the agent section that caused it.
GUI: open the crashed service/page → `Crash report` → download the `.tar.gz`.
File: `Checkmk_Crash*.tar.gz`, containing `crash.info`. It is not a support diagnostics dump
(sddump). A default dump nests the latest crash report of each type: if an sddump is
attached, check its `var/check_mk/crashes/` first; request this file only if the crash in
question is not there.
Full handling rules: see the `cmk-crash-reports` skill.

### CRASH-PAGE-SHOT — the error page itself
Runs as: customer. Risk: read-only.
Ask for a full-window screenshot including the Crash ID and the complete traceback (scrolled
out), not a crop of the first line.

---

## I. GUI / web / performance

### HAR-FILE — browser-side network trace
Runs as: customer, in the browser. Risk: read-only. Sensitive: YES — contains cookies and
session tokens; tell them to attach it to the ticket only.
Proves: which request is slow/failing, and whether it is server-side or rendering.
Instruction: open DevTools (F12) → Network tab → tick "Preserve log" → reproduce → right
click → `Save all as HAR with content`.
Pair it with a screenshot of the browser Console tab if the page renders broken.

### WEB-LOG — the GUI's own log
Runs as: site user. Risk: read-only.
File: `~/var/log/web.log` — GUI exceptions, LDAP debug output, REST API errors.
In a default dump; request it separately only after a reproduction at a raised log level.
Always ask for the timestamp window (see `REPRO-WINDOW`).

### APACHE-LOG — site Apache
Runs as: site user. Risk: read-only.
Files under `~/var/log/apache/` (`error_log`, `access_log`).
Relevant for 110-second timeouts, 502/503s, and high Apache memory.

### WEB-TLS-CHECK — the certificate the web server sends, and its HTTPS configuration
Runs as: root on the Checkmk server. Risk: read-only. Sensitive: no; certificates and file
paths only, never a private key.
On a package installation, the operating system's Apache serves HTTPS, not the site
(User Guide: https://docs.checkmk.com/latest/en/omd_https.html). One block, one file. Fill in
NAME with the name in the browser's address bar, from the ticket when it shows it:

    NAME=checkmk.example.com
    { apachectl -S
      grep -rsniE '^\s*(<VirtualHost|ServerName|ServerAlias|SSLCertificate|SSLCACertificate)' /etc/apache2/sites-enabled /etc/apache2/vhosts.d /etc/httpd/conf.d /etc/httpd/conf
      echo | openssl s_client -connect "$NAME:443" -servername "$NAME" -showcerts
      echo | openssl s_client -connect "$NAME:443" -servername "$NAME" 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
    } > tls_check.txt 2>&1

Then attach tls_check.txt.
Proves, in one file: which virtual host serves port 443 and from which file; which
certificate, chain and CA files Apache is configured with; the chain the server actually
sends, each level with its subject (s:) and issuer (i:), and the verify result ("unable to
get local issuer certificate" means an incomplete chain or an unknown CA); and the SANs and
dates of the certificate it sends. Against the certificate file on disk, this shows whether
Apache still sends an old certificate (not reloaded, or another virtual host or file),
whether the chain is complete, and whether the name in the browser is among the SANs.
Platform:
- Container: HTTPS ends at the component in front of the container (a reverse proxy or
  load balancer). Ask which one, and for its lines that name the certificate files; run
  only the two openssl lines, on any Linux machine that reaches NAME.
- Appliance: the certificate is managed in the appliance web interface, Device settings >
  Web Access (https://docs.checkmk.com/latest/en/appliance_usage.html, "Securing the
  appliance GUI via TLS"). Ask for a screenshot of that page instead of the first two lines;
  run the two openssl lines on any Linux machine that reaches NAME.
- A load balancer or proxy in front: NAME reaches it, so the openssl lines show what it
  sends; then its configuration matters, not Apache's.

### WEB-TLS-BROWSER — the browser's reason
Runs as: customer, in the browser. Risk: read-only.
Only when the ticket does not show it: a screenshot of the browser's warning page with its
error code (for example NET::ERR_CERT_AUTHORITY_INVALID or NET::ERR_CERT_COMMON_NAME_INVALID).
It shows whether the browser's computer trusts the issuing CA, which `WEB-TLS-CHECK` cannot
show: openssl checks the chain against the server's CA store, not the browser's.

### GUI-CONTEXT-SHOTS — the right screenshots
Runs as: customer. Risk: read-only.
A single cropped screenshot is usually not enough. Ask for the pair that shows intent vs
result, and name both pages explicitly. Typical pairs:
- broken view → the view AND `Customize > Views > [view] > edit` (its filters/columns)
- wrong graph → the graph AND `Setup > Hosts > [host] > [service] > Parameters`
- rule not matching → the rule AND the host's `Effective parameters` page
- dashboard problem → the dashboard AND the dashlet's edit dialog
Always ask for the full browser window (URL bar and breadcrumb visible) and the timestamp.

### SELF-MON-GRAPHS — the site monitoring itself
Runs as: customer, in the GUI. Risk: read-only.
Proves: which subsystem saturates, over time — far better than one live snapshot.
Ask for screenshots of these services on the Checkmk server's own host, over a window that
contains the problem (4 h or 24 h):
`Check_MK Helper Usage` / `Fetcher Helper Usage` / `Checker Helper Usage`,
`OMD <site> performance`, `OMD <site> apache`, `Livestatus`, `CPU load`, `Memory`.
If the site does not monitor itself, that is itself the first finding.

### LIVESTATUS-STATUS — core/livestatus counters
Runs as: site user. Risk: read-only.
```
lq "GET status"
```
Equivalent without `lq`:
```
printf "GET status\n" | unixcat ~/tmp/run/live
```

### LIVESTATUS-QUERY — a specific LQL question
Runs as: site user. Risk: read-only.
```
lq "GET services\nColumns: host_name description state last_check\nFilter: host_name = myhost123"
```
Ask for the customer's failing query verbatim plus its error message — most LQL tickets are
a header/column-name problem visible in the query itself.

### RRD-INSPECT / RRD-LOG — graphs and metric storage
Runs as: site user. Risk: read-only.
```
ls -la ~/var/check_mk/rrd/myhost123/
du -sh ~/var/check_mk/rrd
```
Plus `~/var/log/rrdcached.log`. On 2.5+ check whether the site uses the new metrics
backend before assuming per-service `.rrd` files exist (see `platform-notes.md`).

---

## J. Distributed monitoring

### SITE-CONN-TEST — reach the remote site the way Checkmk does
Runs as: site user on the CENTRAL site. Risk: read-only.
Proves: network/proxy/TLS problem vs credentials vs remote-site outage.
```
curl -vk https://REMOTE_HOST/REMOTESITE/check_mk/login.py
nc -zv REMOTE_HOST 6557
```
Ports in play: 6557 Livestatus (TCP), 5672 message broker (RabbitMQ, 2.4+),
6555 notification spooler, 443/8000/8080 web.
Also screenshot `Setup > General > Distributed monitoring` showing the Status column.

### LIVEPROXY-LOG — livestatus proxy
Runs as: site user on the central site. Risk: read-only.
Files: `~/var/log/liveproxyd.log`, `~/var/log/liveproxyd.state` (refreshes every 5 s).
In a default dump.
Raise verbosity in the Livestatus proxy settings if the log is empty at default level.

### SITES-MK — the connection definitions
Runs as: site user. Risk: read-only. Sensitive: yes (may contain secrets).
Files: `~/etc/check_mk/multisite.d/sites.mk`, `~/etc/check_mk/liveproxyd.mk`

### DCD-LOG — dynamic host management
Runs as: site user. Risk: read-only.
File: `~/var/log/dcd.log`. Plus the per-connection Execution history: the clock icon in the
Actions column of `Setup > Hosts > Dynamic host management`.
In a default dump: `dcd.log`, and in every dump the DCD batches and cycles. With a dump
attached or requested, ask only for the Execution history screenshot, if needed.

---

## K. Users / authentication

### LDAP-DEBUG — LDAP/AD sync
Runs as: customer (setting) + site user (file). Risk: writes (log level — revert after).
1. `Setup > General > Global settings > User management > LDAP debug logging` → on
2. `Setup > Users > Users > Synchronize users` (or wait for the sync)
3. Collect `~/var/log/web.log`
4. Turn the setting off again
Config files: `~/etc/check_mk/multisite.d/wato/user_connections.mk`

### AUTH-CONN-SHOT — the connection test
Runs as: customer, in the GUI. Risk: read-only.
`Setup > Users > LDAP & Active Directory > [connection] > Save & test` — screenshot the full
diagnosis output. For SAML, ask instead for a SAML-tracer / HAR of the login attempt
(`HAR-FILE`) plus `~/var/log/web.log`.

---

## L. Updates / packages / licensing

### UPDATE-LOG — the update itself
Runs as: root on the Checkmk server. Risk: impact (this IS the update).
Proves: which conflict or which `cmk-update-config` step failed.
Ask for the FULL terminal output, captured:
```
omd -V 2.4.0p23 update mysite 2>&1 | tee /tmp/update.log
```
Plus `~/var/log/update.log` afterwards. If the failure was in the config-conversion step,
ask for the `cmk-update-config` output specifically.
State in the ask which exact version transition was attempted (from → to).

### PRE-UPDATE-SHOT — what the conflict dialogue offered
Runs as: customer. Risk: read-only.
Screenshot / paste of the conflict prompts and the choices made (`Merged`, `Keep`, `Install`),
and any `omd update --conflict=…` / `--skeleton=` / `--pre-flight=` options used.

### MKP-LIST / LOCAL-DIR-TAR — extensions and local customisations
Runs as: site user. Risk: read-only.
Proves: an MKP or a `~/local/` file incompatible with the new version — the single most
common cause of post-update breakage.
```
mkp list
ls -laR ~/local/ | head -100
```
In a default dump: the MKP lists, and every file under `~/local` in the `file_size` list.
For the files themselves:
```
tar czf /tmp/local-dir.tar.gz -C ~ local
```

### BACKUP-JOB-SHOT — backup / restore configuration and result
Runs as: customer, in the GUI, plus site user for the log. Risk: read-only.
Proves: target unreachable / out of space / encryption key missing vs a Checkmk-side error.
Screenshot `Setup > Maintenance > Backup` showing the job list and the failed job's state,
then open the job and screenshot its full output/log. Ask for the backup target
configuration too (without the credentials). Pair with `DISK-SNAPSHOT` — a failed backup is
a full filesystem more often than anything else.

### LICENSE-SHOT — licensing state
Runs as: customer, in the GUI. Risk: read-only.
Screenshot `Setup > Maintenance > Licensing` including the state banner and the reported
host/service counts. Licensing details are also in `DIAG-DUMP-OPTIONS`
(`Licensing information`).

---

## M. API / integrations

### REST-CURL-VERBOSE — reproduce the API call
Runs as: customer, from the machine that makes the call. Risk: depends on the endpoint —
for a failing GET it is read-only; never ask them to replay a failing POST/DELETE blindly.
Sensitive: YES — the Authorization header contains the automation secret; tell them to
redact it.
```
curl -v \
  --request GET \
  --write-out "\nxxx-status_code=%{http_code}\n" \
  --header "Authorization: Bearer AUTOMATION_USER AUTOMATION_SECRET" \
  --header "Accept: application/json" \
  "http://myserver/mysite/check_mk/api/1.0/domain-types/host_config/collections/all"
```
Ask for the full request AND the full response body — the REST API returns a detailed JSON
error object that usually names the field at fault. Pair with `WEB-LOG` for 500s.

---

## N. Appliance (CMA)

### CMA-DUMP — the appliance's own support diagnostics
Runs as: customer, in the appliance web interface. Risk: read-only. Sensitive: yes.
`Main menu > Support diagnostics` → tick `Disk performance` only if the problem may be
disk-related → `Create dump` → download it with the button at the bottom of the page.
User Guide, section "Service and support", "Support diagnostics" (link the page, name the
section in words): https://docs.checkmk.com/latest/en/appliance_usage.html
This is a SEPARATE file from a site's `DIAG-DUMP`; one never replaces the other. Request it
whenever the open question is, or may be, in the device (resources, firmware, operating
system, network, cluster, backup, web interface), and always for a performance problem on
the appliance. Add the site dump when the question may also be inside a site; for a
problem only in the device, the appliance dump alone. Policy and request text:
cmk-diagnostics-request, "The appliance's own support diagnostics".

### CMA-LOGS — appliance logs
Runs as: customer. Risk: read-only.
`Main menu > View Log Files` in the appliance web interface. Note the system log is
reinitialised on each boot — if the problem predates a reboot, the log is gone; say so
instead of asking.
Local console: Ctrl+Alt+F2 = system log, Ctrl+Alt+F3 = kernel messages, Ctrl+Alt+F1 = status.

---

## O. Config archives (only when nothing else will do)

### WATO-CONFIG-TAR — targeted configuration archive
Runs as: site user. Risk: read-only. Sensitive: yes. Size: moderate.
Ask ONLY when the dump's config options are insufficient and you need the raw files.
Name the narrowest directory that answers the question:
```
tar czf /tmp/wato-conf.tar.gz -C ~ etc/check_mk/conf.d/wato
tar czf /tmp/wato-multisite.tar.gz -C ~ etc/check_mk/multisite.d/wato
```
Other targets, by question: `~/etc/check_mk/mkeventd.d/wato` (EC rules),
`~/etc/check_mk/conf.d/wato/rules.mk` (rules only), `~/etc/apache/` (site Apache config),
`~/var/check_mk/history` (alert/notification history).
Never ask for "a zip of the site" — name the directory and say what you will look for in it.

---

## P. Universal, free add-ons (do not consume an item)

### SYMPTOM-SPEC — what exactly the customer observes
Ask when the ticket names a symptom without its details ("performance problems", "errors",
"it does not work", "we get many notifications"), and say why in one clause:
- Notifications: which host and service, which state, and the text; best a screenshot of
  the service (Monitor > All hosts > the host > the service) with its summary, details and
  graph, or the notification as received. If the ticket names the service, ask for that
  service's details, not which service it is.
- Something slow: which page or action, how long it takes now, and how long before.
- An error: its exact text, copied, or a screenshot of the whole window.
- How they notice it, if the ticket does not say: a notification, a page, users reporting.

### CHANGE-HISTORY — since when, and what changed
Ask when the ticket does not say when the problem started, or says it vaguely ("for a
while", "recently", "suddenly", "again"):
- Since when (a date, or which change) and how often (always, at certain times).
- Whether it worked before, and on which version.
- What changed around then: an update of Checkmk or the operating system, more hosts or
  services, new rules, special agents, plug-ins or extensions, fewer resources for the
  server or VM, a network change.
Never ask what the ticket already says ("since the update to 2.5.0p16"). In a chat, the
intake form asks these; ask only what its answers left open.

### REPRO-WINDOW — make any log searchable
Fold into the same sentence as the log request:
"…and the exact date, time and timezone of the most recent occurrence, plus the host and
service name it affected."
Without this a log file is unusable. It costs the customer nothing.

### REPRO-STEPS — only when genuinely ambiguous
Ask "how can we reproduce this?" ONLY when the issue is intermittent or the description is
ambiguous. Do not ask when the error is clearly described or is a known KB topic — it reads
as not having read the ticket.

### SCREENSHOT-SPEC — how to ask for an image
Name the exact page by its full navigation path, ask for the full browser window (URL and
breadcrumb visible), and say what must be visible in it ("including the Conditions section",
"scrolled to show the whole traceback"). A screenshot request without a named page produces
a useless crop.
When the ticket does not say which page the customer means, ask for a screenshot of the
page where they see or set it, as the whole browser window, so the address bar and the page
title show where it is, and ask for the menu path they took to it.
