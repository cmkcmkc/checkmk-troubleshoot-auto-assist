---
name: cmk-hosts-services-rules
description: >-
  Configuration-side problems with hosts, services, discovery and rules: host tags/labels
  not applying, rules not matching, service discovery not finding/keeping services, cluster
  services, piggyback host mapping, dynamic host config (DCD), time periods, regex conditions.
  Use for Setup configuration and rule-matching issues. category = other (or gui).
---

# Hosts, services, discovery & rules

Signals: "rule not matching", "host tag", "label", "service discovery", "not discovered",
"vanished service", "cluster", "piggyback host", "DCD"/"dynamic host", "time period", "regex".

Priority data:
- The rule in question and its conditions (screenshot: Setup > ... > [rule]; transcribe the
  condition/regex and any Negate toggle — see cmk-attachments; a mismatched condition is a
  very common root cause).
- For discovery: `cmk --debug -vvI <host>` and the service discovery page.
- For DCD: the DCD connection config and Debug DCD KB article.

Rule matching depends on host/service labels, tags and explicit-host conditions; verify the
actual object attributes vs the rule condition rather than trusting the intent.

Common KB (via cmk-references): Debug DCD issues, DCD snmp_v3_credentials unknown field.


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/hosts_setup.html
- https://docs.checkmk.com/2.3.0/en/host_tags.html
- https://docs.checkmk.com/2.3.0/en/labels.html
- https://docs.checkmk.com/2.3.0/en/wato_rules.html
- https://docs.checkmk.com/2.3.0/en/wato_services.html
- https://docs.checkmk.com/2.3.0/en/clustered_services.html
- https://docs.checkmk.com/2.3.0/en/dcd.html
- https://docs.checkmk.com/2.3.0/en/regexes.html
- https://docs.checkmk.com/2.3.0/en/timeperiods.html
