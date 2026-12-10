Topic cmk-performance. Use when: Performance problems: slow GUI, high CPU/RAM/load, fetcher/checker helper exhaustion, slow activation/reload, RRD/IO bottlenecks, scaling issues at large host/service counts. Use for CMC/core tuning and resource-contention symptoms.

# Performance issues

Signals: "slow", "high load", "timeout", "fetcher", "checker", "helper", "RAM",
"performance", "activation takes long", "reload".

Priority data:
- What exactly is slow or notified, and how the customer notices it (`SYMPTOM-SPEC`). For
  notifications: which host and service, its state and text. Notifications about
  Checkmk's own performance come from services of the Checkmk server's own host (listed
  in `SELF-MON-GRAPHS`): ask for that service's details and graph, and if the title or
  description names it, for that one. For "slow": which page or action, and how long.
- Since when, whether it was fine before, and what changed then (`CHANGE-HISTORY`): more
  hosts or services, new special agents or plug-ins, an update, fewer resources for the
  server or VM.
- Self-monitoring graphs over a window that contains the problem (`SELF-MON-GRAPHS`).
- Core statistics: sidebar snap-in "Core statistics" screenshot (helper usage %).
- `omd status` (site user).
- `top`/`htop` from the server (`PROC-SNAPSHOT`, as root; on the appliance there may be no
  root shell).
- Open files of a process, when the ticket suspects them: `PROC-FDS`. A line count from
  lsof is not a count of open files.
- On the appliance: its own support diagnostics (`CMA-DUMP`), in addition to the site
  dump: the sites use the device's CPU, memory and disk (cmk-diagnostics-request).
- For slow activation: Setup > General > Activate pending changes > click the activation log
  entry > screenshot showing per-step durations (restart vs seamless reload).

Evidence → suggestion. Suggest a change only when the evidence on the left is in the
ticket; without it, request that evidence instead:
- Core statistics or self-monitoring graphs show the fetcher or checker helpers saturated →
  raise that helper count. Without helper usage numbers, do not suggest changing helpers.
- Only the GUI is slow, core statistics look normal, and requests time out after about 110
  seconds or Apache uses a lot of memory → Apache MaxRequestWorkers / memory (see the
  110s-timeout KB).
- Hosts go DOWN during activation and the activation log shows a full core restart instead
  of a seamless reload → look for a regression werk for the customer's exact version (see
  cmk-references) before recommending anything.
