Topic cmk-agent-extensions. Use when: Problems with agent plug-ins / extensions and the data they collect: databases (Oracle, MySQL, MSSQL), log-file monitoring, file/filestats monitoring, cronjob/time-based process monitoring, HW/SW inventory, and Robotmk synthetic monitoring (the Robotmk scheduler, RCC environment builds, plans). Use when a specific agent plug-in or its output is the issue rather than the base agent connection.

# Agent extensions (plug-ins, DBs, logfiles, inventory)

Signals: "Oracle", "MSSQL"/"SQL Server", "MySQL", "logwatch"/"log file", "filestats",
"mk_logwatch", "cronjob"/"mk-job", "HW/SW inventory", "inventory disappearing", "Robotmk",
"RCC", "conda.yaml", "robot.yaml", "synthetic monitoring".

Priority data:
- Which plug-in and whether it is deployed (bakery vs manual) on the monitored host.
- Raw agent section for that plug-in (from `cmk -d <host>` — look for the relevant `<<<...>>>`).
- Plug-in config (DB instance config, logwatch patterns, etc.) and any plug-in error text.
- Windows event log or log file messages that never arrived, in logwatch or in the Event
  Console: the agent's state with the position up to which it has sent
  (`AGENT-WIN-STATE`, `LOGWATCH-STATE`) and the event on the host (`WIN-EVENT-CHECK`); the
  hops and hypotheses are in cmk-event-console, "Events that do not show in the Event
  Console". Never `cmk -d` for such a host: the fetch takes the new messages.

Robotmk (Checkmk Synthetic Monitoring, commercial editions), for a whole case:
- The Robotmk scheduler rule for the test host (`ROBOTMK-RULE`), as a screenshot of the
  whole rule. For an environment build: the robot.yaml path and the time limit for
  building the environment, RCC profile configuration (proxy servers), and Execute plan
  as a specific user.
- robot.yaml and conda.yaml (`ROBOTMK-FILES`); if the customer changed one, before and
  after the change.
- The scheduler's verbose output (`ROBOTMK-DEBUG`) and the environment build logs
  (`ROBOTMK-ENV-LOGS`).
- The test host's operating system, and how it reaches the internet: directly, through a
  proxy, or not at all with the offline mode (a ZIP catalog or an RCCRemote server);
  building the environment downloads Python and its packages.
The environment build runs on the test host, outside the site: request these items, not a
site dump, unless the open question is also inside the site.

Note the base-agent connection is covered by cmk-agents; use this skill when the agent
connects fine but a specific plug-in/section is missing or wrong.
