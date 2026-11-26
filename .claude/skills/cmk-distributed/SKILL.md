---
name: cmk-distributed
description: >-
  Distributed-monitoring problems: remote/slave sites not connecting, "Cannot connect to
  remote site", livestatus proxy issues, replication/sync failures, distributed activation,
  and the Checkmk Relay (2.5+, Ultimate). Use for multi-site setups. category = distributed.
---

# Distributed monitoring

Signals: "remote site", "central/slave site", "Cannot connect to remote site",
"livestatus proxy", "replication", "sync", "distributed", "relay".

Priority data:
- Which sites and the topology (central + which remotes).
- Connection state: Setup > General > Distributed monitoring screenshot.
- Livestatus reachability between sites (ports; see the Ports doc).
- A support-diagnostics dump from EACH affected site (see cmk-diagnostics-request).

Common KB (via cmk-references): Distributed Monitoring category, "Cannot connect to remote
site". For Relay-specific setups link the relay doc (2.5+, Ultimate only).


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/distributed_monitoring.html
- https://docs.checkmk.com/latest/en/relay.html
