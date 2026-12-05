Topic cmk-event-console. Use when: Event Console (EC) and alert-handler problems: syslog/SNMP-trap events not appearing, EC rules not matching, event states, alert handlers not firing, mkeventd errors. Use for Setup > Events > Event Console and alert handlers.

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

Common KB (via cmk-references): Event Console category, "KeyError cmk mkeventd EventServer".

## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/ec.html
- https://docs.checkmk.com/2.3.0/en/alert_handlers.html
