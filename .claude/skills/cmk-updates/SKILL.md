---
name: cmk-updates
description: >-
  Update/upgrade/migration problems: broken after update, incompatible config, migration
  errors, "omd update" failures, version-jump issues. Use for problems that appeared after
  or during a version change. category = update.
---

# Update / upgrade issues

Signals: "update", "upgrade", "migration", "broken after update", "incompatible".

Priority data:
- `omd version` output.
- `~/var/log/update.log`.
- Crash reports from GUI: Setup > General > Crash reports (see cmk-crash-reports).
- Support diagnostics WITH "Local files and MKPs" enabled (if a dump is attached but missing
  this option, request a new one with it enabled; if none attached, ask for it with this option).

Check the update matrix for supported version jumps and known regressions via werks.

Common KB (via cmk-references): Upgrade 2.3 to 2.4 "ui-job-scheduler" error, "cmk.influxdb"
KeyError during update 2.2.0, "incompatible user IDs", "omd.service exited status=2".


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.4.0/en/update.html
- https://docs.checkmk.com/latest/en/update_major.html
- https://docs.checkmk.com/latest/en/update_matrix.html
