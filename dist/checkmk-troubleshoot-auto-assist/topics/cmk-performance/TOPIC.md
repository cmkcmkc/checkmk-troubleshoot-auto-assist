Topic cmk-performance. Use when: Performance problems: slow GUI, high CPU/RAM/load, fetcher/checker helper exhaustion, slow activation/reload, RRD/IO bottlenecks, scaling issues at large host/service counts. Use for CMC/core tuning and resource-contention symptoms.

# Performance issues

Signals: "slow", "high load", "timeout", "fetcher", "checker", "helper", "RAM",
"performance", "activation takes long", "reload".

Priority data:
- Core statistics: sidebar snap-in "Core statistics" screenshot (helper usage %).
- `omd status` (site user).
- `top`/`htop` from the server.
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

Common KB (via cmk-references): CMC category, RRD, 110 second timeouts / high memory apache,
"Error creating RRD: Too many links".

## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/cmc.html
- https://docs.checkmk.com/2.3.0/en/cmc_differences.html
