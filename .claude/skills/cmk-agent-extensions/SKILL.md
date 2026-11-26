---
name: cmk-agent-extensions
description: >-
  Problems with agent plug-ins / extensions and the data they collect: databases (Oracle,
  MySQL, MSSQL), log-file monitoring, file/filestats monitoring, cronjob/time-based process
  monitoring, and HW/SW inventory. Use when a specific agent plug-in or its output is the
  issue rather than the base agent connection. category = agent.
---

# Agent extensions (plug-ins, DBs, logfiles, inventory)

Signals: "Oracle", "MSSQL"/"SQL Server", "MySQL", "logwatch"/"log file", "filestats",
"mk_logwatch", "cronjob"/"mk-job", "HW/SW inventory", "inventory disappearing".

Priority data:
- Which plug-in and whether it is deployed (bakery vs manual) on the monitored host.
- Raw agent section for that plug-in (from `cmk -d <host>` — look for the relevant `<<<...>>>`).
- Plug-in config (DB instance config, logwatch patterns, etc.) and any plug-in error text.

Note the base-agent connection is covered by cmk-agents; use this skill when the agent
connects fine but a specific plug-in/section is missing or wrong.

Common KB (via cmk-references): Checks & Agents, Debug inventory disappearing/reappearing.


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/monitoring_oracle.html
- https://docs.checkmk.com/2.3.0/en/monitoring_mssql.html
- https://docs.checkmk.com/2.3.0/en/monitoring_mysql.html
- https://docs.checkmk.com/2.3.0/en/monitoring_logfiles.html
- https://docs.checkmk.com/2.3.0/en/mk_filestats.html
- https://docs.checkmk.com/2.3.0/en/monitoring_jobs.html
- https://docs.checkmk.com/2.3.0/en/inventory.html
