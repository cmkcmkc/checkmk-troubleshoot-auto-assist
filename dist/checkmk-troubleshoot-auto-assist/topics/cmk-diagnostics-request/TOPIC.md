Topic cmk-diagnostics-request. Use when: Decide whether to request a support diagnostics dump (sddump) and how many diagnostic items to ask for, recognize an attached dump, and know what a dump contains so nothing in it is requested separately. Use on every troubleshooting reply. Covers the limits on data requests, distributed sites, the appliance's own support diagnostics, and the exact dump request text.

# Support diagnostics & data-request rules

This skill owns the policy: whether to request data at all, whether to request a support
diagnostics dump, and how many items. Which artifact to request, with its exact command, is
in cmk-data-gathering.

## Limits
1. If the customer's data already proves the cause (a SOLUTION), request nothing, not
   even a dump. If docs or a werk explain the problem but the customer's data does not
   yet show that this is what happens on their system, it is PARTIAL (reply rule 2):
   give the explanation and request the data that would show it, the dump included when
   the question is, or may be, inside the site. Informational questions that do not
   depend on the customer's setup (see cmk-cve-advisory) never get a data request. A
   feature or change request gets no dump and no logs, only what shows what the customer
   means (reply rules 2 and 5).
2. How many items, plus the dump: when the customer reads the reply later (a support
   ticket or an email), every relevant item in this reply; in a live chat, at most two per
   reply, the rest in a later reply (reply rule 5).
3. Never request separately what a dump contains (see "What a dump contains") when a dump
   is attached or requested in the same reply: no log files, no ls listing of a site
   directory, no omd version, omd sites, df, mkp list or configuration files.

## When to request a dump
Never when one is attached. Otherwise:
- SOLUTION, proven by the customer's own data: never.
- DATA REQUEST or PARTIAL on a problem, also when docs or a werk explain it: only when the
  open question is, or may be, answered inside the Checkmk site: its files (which exist,
  their owner, permissions and change times), configuration, logs, daemon states, crash
  reports, packages and versions, MKPs, or the server's resources. If the open question
  lies entirely outside the site (a monitored host or device, the network, a cloud API,
  an identity provider, a mail server, the configuration of the container runtime, the
  operating system's web server or a proxy in front of the site, such as for HTTPS and
  certificates), ask for that item instead. If it has both parts, request both. When in
  doubt, request the dump.
- Distributed monitoring: request a dump from the central site and from each affected
  remote site; if several remote sites show the same problem, from at least one of them,
  named in the request. A problem between sites (activation of changes, replication,
  changes made on a remote site, the connection) involves both the central site and the
  remote site. If only some dumps are attached, request the others.
- Checkmk appliance (virtual or hardware): also the appliance's own support diagnostics
  when the open question is, or may be, in the device; see the next section.

## The appliance's own support diagnostics
A Checkmk appliance creates its own support diagnostics in its web interface. It is a
separate file from the dump of a site: one never replaces the other, and both may be
requested in the same reply. Request it when the open question is, or may be, in the
device: its resources (CPU, memory, disk), firmware, operating system, network, cluster,
backup or web interface; for a performance problem always, as the sites use the device's
CPU, memory and disk. Request the site dump as well when the question may also be inside
a site; a problem only inside a site's configuration (a rule, a notification setting)
needs only the site dump. Never when the customer attached it or says they did. Steps:
`CMA-DUMP` in cmk-data-gathering. Request text, after
the site dump paragraph; tick Disk performance only when the problem may be disk-related.
The User Guide does not list what this dump contains: say only that it holds information
about the appliance itself, never which values or files are in it.

  Please also provide the support diagnostics of the appliance itself, a separate file
  from the site's dump, with information about the appliance. In the appliance's web
  interface, choose Support diagnostics in the main menu[, tick Disk performance], click
  Create dump, and download the file with the button at the bottom of the page. The User
  Guide describes this in the section "Service and support", "Support diagnostics":
    https://docs.checkmk.com/latest/en/appliance_usage.html

## Recognize an attached dump
- A file whose name contains "sddump", in any case. It is usually sddump_<uuid>.tar.gz,
  but customers may rename it.
- A .tar.gz the customer calls a support diagnostics dump or package, or a message saying
  they attached one.
- An archive whose files include general.json together with file_size.csv,
  parameters_<time>.json or console_<time>.log in the same folder: a renamed dump.
A crash report (Checkmk_Crash*.tar.gz, with crash.info at its top level) is not a dump and
never counts as one; see cmk-crash-reports.

## Using an attached dump
- Confirm it by file name. Do not request another dump, unless it lacks an option the
  problem needs: then request a new one and name exactly that option.
- Read it together with the description and the other attachments, and quote what you use
  (reply rule 3).
- Check what it holds before asking for anything: the parameters file (from 2.4) lists the
  options it was created with; otherwise look at which files are present.
- Logs and states are as of its creation. If the problem must happen again to show in the
  logs, say so: reproduce it first, then create the dump.
- It holds only the latest crash report of each type. Match the crash ID or time before
  asking for a crash report file.

## An attached dump you cannot read
A dump may be attached while its content is not available to you, for example because it
is too large to be read here; the attachment list then says so. Then:
- It still counts as attached: request no other dump, and nothing it holds (Limits 3).
- Do not guess what it shows, and present no cause that only the dump could prove.
- Answer from everything else: the description, the other attachments (a readable dump of
  another site included) and official docs. Request only items that lie outside the dump.
- Say in the reply, by file name, that a Checkmk support engineer reviews the dump, and
  what this reply is based on, for example:
    The support diagnostics dump FILE is reviewed separately by a Checkmk support
    engineer. This reply is based on [the description, the screenshots, the dump of site
    X].
  This one statement about our next step is allowed (reply rule 7); add no timeline and no
  promised result.

## What a dump contains
Source: cmk/base/diagnostics.py and cmk/gui/wato/pages/diagnostics.py, Checkmk 2.2 to 2.5.

Always:
- general (OS, Checkmk version and edition, core, Python, architecture, time), perfdata
  (helpers, hosts, services), hwinfo (CPU, memory, load), vendorinfo, environment (the
  site user's environment variables), pip_freeze, dpkg_packages or rpm_packages, selinux,
  appliance (Checkmk appliance only).
- file_size: every file in the site with size, owner, group, mode and change time,
  including ~/tmp, ~/etc, ~/var and ~/local. Never ask for ls -l of a site directory.
- dcd: DCD batches and cycles (cmk-dcd -Bv and -Cv), commercial editions.
- From 2.4: parameters, and the output of df, df -i, ip a, ss -tulpen, w and top.

Added by the default ticks in Setup > Maintenance > Support diagnostics, which our request
asks for:
- Local Files and MKPs: mkp list, mkp find, mkp show-all.
- OMD Config: etc/omd (Apache mode, core, Livestatus TCP, event daemon, TMPFS).
- Checkmk Overview: sites with version and edition, host and service counts, helper usage,
  and the state of Apache, core, crontab, DCD, liveproxyd, mkeventd, mknotifyd and
  rrdcached. Present only if the Checkmk server itself is monitored with HW/SW inventory.
- Crash Reports: the latest crash report of each type, as
  var/check_mk/crashes/<type>/<crash-id>.tar.gz, each with crash.info.
- Log files of medium and low sensitivity in var/log, for example web.log, cmc.log,
  dcd.log, notify.log, mknotifyd.log, mkeventd.log, liveproxyd.log and liveproxyd.state,
  alerts.log, security.log, rrdcached.log, apache/error_log, update.log and the
  agent-receiver logs. Not apache/access_log. Only files ending in .log, .1 or .state:
  each log and its first rotation, so about one to two days of a log the site rotates
  daily, such as mkeventd.log. For an older problem: `LOG-ROTATED` in the catalog.
- Configuration files of medium and low sensitivity: etc/check_mk *.mk and *.conf.
- Performance Graphs of Checkmk Server (commercial editions): 25 hours and 35 days.
- Component specific: Business Intelligence, CMC (core files and cmcdump), Licensing.
- From 2.4: Apache Config.
Only when chosen explicitly: Global Settings, Hosts and Folders, Notifications, Autocheck
files, BI runtime data, and files of high sensitivity.

cmk --create-diagnostics-dump without flags creates only the "always" part. The flags for
the other parts: --local-files, --omd-config, --checkmk-overview HOST, --checkmk-crashes,
--checkmk-log-files, --checkmk-config-files, --checkmk-core-files,
--checkmk-licensing-files, --performance-graphs HOST.

## Request text
Put the dump request last, after the specific items. Use this text; replace SITE with the
site name, and the bracketed part with one sentence on what in the dump bears on the open
question (for example "its web.log and the state of liveproxyd show where the GUI
waits"):

  Additionally, please provide a support diagnostics dump of the site SITE: [what in it
  bears on the problem]. Detailed instructions on how to create a support diagnostics
  package are available in our official guide:
    https://docs.checkmk.com/latest/en/support_diagnostics.html
  Default ticks on the checkboxes should be sufficient for now. If creating the dump leads
  to an error, please attach the error message to this ticket.

For several sites, write "a support diagnostics dump of each of these sites: the central
site CENTRAL and the remote site REMOTE", and say what in each bears on the problem.

For a Checkmk Cloud (SaaS) customer, the guide is
https://docs.checkmk.com/saas/en/support_diagnostics.html: it describes the dump in
Checkmk Cloud, which has one site and no command line.

## Reproduction steps
Ask "How can we reproduce this?" only when the problem is intermittent or ambiguous, not
when the error is clearly described or is a known KB topic.
