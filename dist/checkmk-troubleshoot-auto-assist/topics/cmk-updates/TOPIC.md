Topic cmk-updates. Use when: Update/upgrade/migration problems: broken after update, incompatible config, migration errors, "omd update" failures, version-jump issues. Use for problems that appeared after or during a version change.

# Update / upgrade issues

Signals: "update", "upgrade", "migration", "broken after update", "incompatible".

Priority data:
- The version transition (from → to). The current version is in the ticket and in every
  dump (`general`; installed packages in `dpkg_packages`/`rpm_packages`): never ask for
  `omd version` when it is known; ask only for the version they came from, if unknown.
- `~/var/log/update.log` (in a default dump).
- Crash reports from GUI: Setup > General > Crash reports (see cmk-crash-reports).
- Support diagnostics WITH "Local files and MKPs" (ticked by default in the GUI). If an
  attached dump lacks it, request a new one with it enabled.

Check the update matrix for supported version jumps and known regressions via werks. Call it
a regression only when a verified werk matches the customer's version and symptom.

Common KB (via cmk-references): Upgrade 2.3 to 2.4 "ui-job-scheduler" error, "cmk.influxdb"
KeyError during update 2.2.0, "incompatible user IDs", "omd.service exited status=2".

## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.4.0/en/update.html
- https://docs.checkmk.com/latest/en/update_major.html
- https://docs.checkmk.com/latest/en/update_matrix.html
