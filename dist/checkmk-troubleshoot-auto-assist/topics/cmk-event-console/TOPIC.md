Topic cmk-event-console. Use when: Event Console (EC) and alert-handler problems: syslog, SNMP-trap or agent-forwarded events (Windows event log, log files) not appearing, for all or only some hosts, EC rules not matching, event states, alert handlers not firing, mkeventd errors, and a busy or slow Event Console (errors on its status socket, slow event views, a large event history). Use for Setup > Events > Event Console and alert handlers.

# Event Console & alert handlers

Signals: "event console", "EC", "syslog", "SNMP trap", "mkeventd", "alert handler",
"event not matching", "no events".

Priority data:
- Which input path: syslog (UDP/TCP port), SNMP traps, or piped from the monitoring core.
- EC rule pack / rule screenshot: Setup > Events > Event Console > [rule pack] > [rule].
- `~/var/log/mkeventd.log` (in a default dump).
- For alert handlers: the handler rule + `~/var/log/alerts.log` (in a default dump).

Hypotheses to test: rule ordering / "stop processing" flags, expected regex vs actual message
text, and mkeventd not running. Name one to the customer only when the rule screenshot,
mkeventd.log or the actual message text shows it.

## Events that do not show in the Event Console

Signals: an event the customer expected (a Windows event ID, a log line, a trap, a syslog
message) is missing for some hosts or at some times, while the same rule matches for others
(the hits of the rule show that it matches elsewhere).

A whole case here follows the message from its source to the Event Console, with evidence
for each hop. The message can be lost at any hop, so no item below waits for the result of
another: all of them are relevant now (reply rule 5). Request each as its own numbered
item, all in one reply, also when you request a dump, and leave none out:
1. The source: the event on the affected hosts, with its time and record number, and the
   records around it (`WIN-EVENT-CHECK`).
2. The sender's log and state: the agent's log and state folders (`AGENT-WIN-STATE`; log
   files: `LOGWATCH-STATE`). For syslog and SNMP traps: the target and protocol set on the
   device.
3. The sender's output: the agent output taken on the host (`AGENT-OUTPUT-WINDOWS`), never
   a fetch from the Checkmk server (`cmk -d`), which takes the new messages away from the
   forwarding.
4. The forwarding: whether the messages go through the rule "Logwatch Event Console
   Forwarding", as a screenshot of the rule and whether it applies to the host, and the
   host's service "Log Forwarding" at that time (`EC-FORWARDING`).
5. The site, as a question: are the hosts monitored by the central site or a remote site,
   and which site's Event Console gets their events?
6. The receiver: what that Event Console recorded for the host at that time, next to a host
   where the event arrived (`EC-HISTORY`).
7. The rule: a screenshot of the rule with its conditions and its counting, timing and
   rewriting settings, and in the same item the alternative of the whole rule pack as an
   MKP (`EC-RULEPACK`).
8. The simulator: its result for the message exactly as the Event Console receives it
   (`EC-SIMULATE`).
9. A reproduction, as a question: can the problem be reproduced, for example on a test
   host, while the Event Console logs in debug mode (`EC-LOG-DEBUG`)?
With the dump request, say that a dump holds only about the last one to two days of
mkeventd.log, and give the command for the rotated files (`LOG-ROTATED`) for the case that
the dump no longer covers the time of the problem.

Say in the reply what the customer's own evidence shows, field by field (cmk-attachments):
an exported event's record number, its time in UTC and local time, its level and codes. A
Windows Event ID 41 with BugcheckCode 0 and all parameters 0x0 records no stop error on
that machine, which Microsoft lists for an interrupted power supply (for a VM: its host
failed), even if the customer calls it a blue screen; a hard power-off is when the
hypothesis on record numbers below can apply. Compare a host where the event arrived with
one where it did not.

Hypotheses to test, never to state without the data:
- The agent did not send it: its settings leave out the log or the level; or the event's
  record number was not higher than the position the agent had stored. The Windows agent
  stores, per event log and caller, the number of the last record it has sent and sends
  only records with a higher number (`AGENT-WIN-STATE`). If Windows loses its last records
  in a hard power-off, the records written at the next start, such as Event ID 41, can get
  numbers the agent already counts as sent. Without a stored position (a new caller, or a
  state file a power-off left empty or damaged), the agent starts at the end of the log, so
  the records written before its first run, such as Event ID 41 at the start, are never
  sent. The test: the record numbers before and after the restart (`WIN-EVENT-CHECK`) and
  the state files with their times (`AGENT-WIN-STATE`), next to what the Event Console got
  from the host before and after it (`EC-HISTORY`).
- The forwarding did not apply or failed: no "Log Forwarding" service on the host (the rule
  takes effect after a service discovery), or "Spooled", "Dropped" or "Failed to forward"
  in it at that time; syslog over UDP to another site.
- The Event Console received it, but no rule turned it into an event: the text, host name
  or application differ from what the rule expects, an earlier rule matched first, or its
  counting or timing settings held it back.
Windows writes Event ID 41 at the next start, not at the failure (Microsoft Learn, "Event
ID 41 The system has rebooted without cleanly shutting down first").

## A busy Event Console: errors on status queries, slow event views

Signals: errors that name mkeventd or its status socket in the core log (cmc.log), in
web.log or on the Event Console views ("cannot send request", "Transport endpoint is not
connected", "Connection refused", timeouts); slow event views; many events, many people or
many checks reading events; more errors in busy hours.

How the Event Console is read (User Guide, ec.html, "The status interface" and "Files and
directories"): GUI requests go to the monitoring core, which passes them on to the Unix
socket ~/tmp/run/mkeventd/status, one request per connection. Every service of the rule
set "Check event state in Event Console" (named "Events" or "Events <item>") connects to
the Event Console on each check, by default to the same socket. The current events are
kept in ~/var/mkeventd/status. From Checkmk 2.4 on, the event history is an SQLite
database, history.sqlite in ~/var/mkeventd/history (werks 17756 and 18206); before 2.4,
one text file per day. The User Guide still describes the text files.

A whole case here is the load, not only the error: request what support needs to rebuild
it, all in one reply (catalog section G in cmk-data-gathering). Ask for the first three
also when you request a dump:
- `EC-SIZE`: the size of the event history and of the current events.
- `EC-STATS`: the graphs of the service "OMD <site> Event Console" over a day with the
  errors, and the "Event console performance" snap-in while they occur: the graphs too,
  since the snap-in shows only the last minute.
- `EC-CHECKS`: how many "Check event state in Event Console" services there are, their
  check interval, and how many people work in the Event Console views at the same time.
- `EC-SETTINGS`: the Event Console's settings, which a default dump contains (name them in
  the dump item), and a screenshot of its rule packs, which it does not contain.
- If the customer sees errors in the GUI: a screenshot of the page with the message, and
  its menu path.
- The core log lines with the error and mkeventd.log for the same time (both in a default
  dump), with the date, time and timezone of an occurrence and how often it happens.
- In a distributed setup: which site's Event Console the errors name, and which sites run
  on the same server. The dumps: the central site and the affected site.
The customer's own counts and suspicions (for example open files counted with lsof) are
data to check, not the cause: quote them as theirs and request the measurement that
settles them (`PROC-FDS` for open files, for the process they name and for the Event
Console).

Hypotheses to test, never to state without the data:
- More connections than the Event Console serves: since werk 17754 (2.3.0p35, 2.4.0p5) it
  serves at most 900 connections at once, further ones wait in the queue of the status
  socket (the setting "Max. number of pending connections to the status socket"), and when
  that queue is full the client gets an error. The same werk names a hard limit of 1024
  file descriptors in the Event Console, set by its use of select(): request the Event
  Console's own open files too (`PROC-FDS` with the process ID from
  ~/tmp/run/mkeventd/pid), not only the core's.
- A large history database or its housekeeping (improved for huge histories in 2.4.0p15).
  The setting "Event history lifetime" (365 days by default) sets how long it keeps events.
- Many current events (User Guide, "The count of current events": over about 5,000 the
  performance deteriorates).
- A slow rule chain (many rule tries per hit).
A werk that describes the mechanism is not proof that it happens on the customer's system
(reply rule 2): give it as the explanation only with the data request that would show it.
