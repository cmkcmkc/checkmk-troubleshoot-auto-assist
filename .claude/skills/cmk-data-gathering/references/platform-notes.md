# Platform, version and edition variance

Read this whenever the ticket is NOT a plain 2.3/2.4 Linux site, or whenever a recipe in
`catalog.md` is marked version-dependent.

**Rule:** if you are not certain a path or flag exists in the customer's exact version, ask
for the artifact by its GUI route instead of a CLI flag, or ask them to confirm with
`--help`. A command that errors out costs a full round trip and credibility.

---

## Version-dependent paths and flags

| Thing | Version | Value |
|---|---|---|
| Special-agent VCR/debug output dir | 2.2.0p42 – 2.4.0p22 | `~/tmp/debug/` |
| Special-agent VCR/debug output dir | 2.5.0 and newer | `~/tmp/check_mk/debug/` |
| Agent controller (`cmk-agent-ctl`, TLS, registration) | 2.1 and newer | present |
| Agent transport | 2.0 and older | xinetd / plain TCP 6556, no controller, no registration |
| `cmk-agent-ctl dump` as the way to get host-side output | 2.1 and newer | use it |
| Message broker (RabbitMQ, port 5672) between sites | 2.4 and newer | exists |
| Checkmk Relay | 2.5 and newer, Ultimate | exists |
| Metrics backend | 2.5 and newer | new backend — do not assume per-service `.rrd` files exist before asking for `RRD-INSPECT`; confirm which backend the site uses first |
| `omd update` interactive options `--skeleton=` / `--pre-flight=` | newer versions | shown in current docs; on older versions use `--conflict=` |

If a customer is on a version older than the oldest row above, prefer GUI routes and
`SITE-LOG-TAR` / `OMD-STATUS` over version-specific CLI flags.

---

## Edition differences (do not ask for what the edition does not have)

| Absent in RAW (CRE) | Consequence for data requests |
|---|---|
| CMC (Micro Core) | No `~/var/log/cmc.log`, no CMC dump option, no helper-usage services. Use Nagios-side artefacts: `~/var/nagios/debug.log`, `nagios.log`. |
| Livestatus proxy | No `~/var/log/liveproxyd.log` — connections are direct; ask `SITE-CONN-TEST` instead. |
| Notification spooler (mknotifyd) | No `~/var/log/mknotifyd.log`; notifications are handled inline — `NOTIFY-LOG-FULL` only. |
| Agent Bakery | No baked agents; agent config is manual — ask for the file, not the bakery rule. |
| `Performance Graphs of Checkmk Server` dump option | Ask for `SELF-MON-GRAPHS` screenshots instead. |
| Reporting / SLA / predictive monitoring | Do not request their artefacts. |

Commercial editions (CEE/CCE/CME, and the 2.5 Pro / Ultimate / Ultimate-MT naming) have all
of the above. Check the ticket's `checkmk_edition` before selecting a recipe; if it is
missing, prefer edition-neutral recipes and say which one you need if it turns out to be RAW.

---

## Host platform

**Linux monitored host** — paths as in the catalog: agent `/usr/lib/check_mk_agent/plugins/`,
config `/etc/check_mk/`, state `/var/lib/check_mk_agent/`, controller registry
`/var/lib/cmk-agent/registered_connections.json`. systemd 219+ is required for the
socket-activated agent; on older init systems expect xinetd.

**Windows monitored host** — always give PowerShell syntax with the full quoted path and the
`&` call operator; a bare path fails in PowerShell. Program dir
`C:\Program Files (x86)\checkmk\service\`, data dir `C:\ProgramData\checkmk\agent\`
(`log\`, `config\`, `plugins\`, `state\`, `bakery\`). Ask for output redirected to a file
(`| Out-File -Encoding utf8 C:\Temp\out.txt`) — customers cannot copy long console output
reliably. Services: `check_mk_agent`, `cmk-agent-ctl-daemon`.

**AIX / Solaris / FreeBSD agents** — shell-script agents; `check_mk_agent` runs directly, no
controller. Ask for `check_mk_agent > /tmp/agent.txt 2>&1` and the agent version line.

**Checkmk server in a container (Docker, Podman, Kubernetes)** — site commands run inside
the container as the site user: `docker exec -it -u SITE CONTAINER bash`, then the command.
`journalctl`/`systemctl` do not apply; ask for `docker logs CONTAINER` instead of
`SYSTEM-JOURNAL`.
The site's `~/tmp` is a temporary filesystem provided by the container (the `--tmpfs`
option of `docker run`). Source, for Checkmk support only and never in the reply:
`omd/packages/omd/omdlib/tmpfs.py` and `omdlib/main.py`
(https://github.com/Checkmk/checkmk/blob/v2.4.0p42/omd/packages/omd/omdlib/tmpfs.py):
- When a site starts, it fills `~/tmp` with its folder structure (for example `lock`,
  `nagios`, `nagvis`, `php`, `pnp4nagios`) and writes the file `~/tmp/initialized` — but
  ONLY if `~/tmp` is empty at that moment. If anything wrote into `~/tmp` before the first
  site start, the initialization is skipped: the folders and `initialized` are missing,
  and components that need them fail.
- `omd stop`, `omd start` and `omd restart` do not empty `~/tmp`. Restarting the site does
  not repair a skipped initialization, because the temporary filesystem keeps its contents
  until the container itself is restarted.
- Ways to an empty `~/tmp`: restart the container; or, with the site stopped, run
  `omd umount` inside the container, which clears the directory when the container owns
  the mount; then start the site.
Signs in a ticket: `~/tmp/initialized` missing, folders missing from `~/tmp` compared with
a working site, `~/tmp` entries older than the site's initialization.

**Checkmk appliance (CMA)** — the customer may have no root shell. Prefer the appliance web
interface: `CMA-DUMP` and `CMA-LOGS`. Site-level commands still work if they can open a
site shell, but never make a shell the only route you offer. The appliance has its own
support diagnostics (`CMA-DUMP`), separate from a site's dump: request it, with the site
dump or alone, whenever the question may lie in the device (resources, firmware,
operating system, network, cluster, backup), and always for a performance problem.

**Checkmk Cloud (SaaS)** — the customer has no command line and no access to the site
directory (https://docs.checkmk.com/saas/en/cce.html, "Restrictions"): never ask for a
site command or a file from the site; ask for GUI data only (screenshots with the menu
path, the GUI's own views and analyses). The support diagnostics dump is made in
the GUI (Setup > Maintenance > Support diagnostics) and is needed in Checkmk Cloud too:
link https://docs.checkmk.com/saas/en/support_diagnostics.html, never the /latest/ page.
Creating and deleting users, site management, backups and licenses are done in the admin
panel, not in the Checkmk interface, and Checkmk Cloud uses Amazon Cognito as its identity
provider (cce.html, "Functions implemented differently"). For anything else that differs
from self-hosted Checkmk and that no Cloud source covers, hand off (rule 6) rather than
apply what self-hosted Checkmk does.

**Distributed setup** — say explicitly WHICH site each command runs on. Central-site output
for a remote-site problem is a wasted round trip. Fetching/agent artefacts come from the
site that actually monitors the host.

---

## Sensitivity classes

| Artifact | Contains |
|---|---|
| VCR trace, special-agent debug output | API credentials in the command line, full API responses |
| HAR file | Session cookies, auth headers, full page payloads |
| Support diagnostics dump | Config, hostnames, IPs, possibly secrets — offer the "Pack only Low sensitivity files" option if the customer objects |
| `sites.mk`, `liveproxyd.mk`, plug-in `.cfg` files | Site secrets, DB credentials |
| SNMP CLI probe | Community string / v3 credentials on the command line |
| REST curl | The automation secret in the Authorization header |

For any of these, add one clause: the customer may redact secrets before attaching, and
should attach to the ticket rather than paste into a public channel.

---

## Size

SNMP walks of large chassis, raw agent output of busy hosts, `~/var/log` archives and HAR
files routinely exceed attachment limits. Always ask for the file gzipped (`gzip FILE`, or
`tar czf`), and if it is still too large, ask for the first N lines plus the section that
matters rather than a truncated upload the customer picks arbitrarily.
