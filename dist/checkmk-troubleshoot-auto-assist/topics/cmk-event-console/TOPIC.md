Topic cmk-event-console. Use when: Event Console (EC) and alert-handler problems: syslog/SNMP-trap events not appearing, EC rules not matching, event states, alert handlers not firing, mkeventd errors, and a busy or slow Event Console (errors on its status socket, slow event views, a large event history). Use for Setup > Events > Event Console and alert handlers.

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
