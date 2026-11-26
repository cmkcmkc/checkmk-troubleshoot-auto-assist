---
name: cmk-performance
description: >-
  Performance problems: slow GUI, high CPU/RAM/load, fetcher/checker helper exhaustion, slow
  activation/reload, RRD/IO bottlenecks, scaling issues at large host/service counts. Use for
  CMC/core tuning and resource-contention symptoms. category = performance.
---

# Performance issues

Signals: "slow", "high load", "timeout", "fetcher", "checker", "helper", "RAM",
"performance", "activation takes long", "reload".

Priority data:
- Core statistics: sidebar snap-in "Core statistics" screenshot (helper usage %).
- `omd status` (site user).
- `top`/`htop` from the server.
- For slow activation: Setup > General > Activate pending changes > click the activation log
  entry > screenshot showing per-step durations (restart vs seamless reload).

Reasoning: helper pool saturation → increase fetcher/checker helpers. GUI-only slowness →
Apache MaxRequestWorkers / memory (see the 110s-timeout KB). Hosts going DOWN during
activation → suspect a full core restart instead of a seamless reload; check for known
regressions via werks (see cmk-references).

Common KB (via cmk-references): CMC category, RRD, 110 second timeouts / high memory apache,
"Error creating RRD: Too many links".


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/cmc.html
- https://docs.checkmk.com/2.3.0/en/cmc_differences.html
