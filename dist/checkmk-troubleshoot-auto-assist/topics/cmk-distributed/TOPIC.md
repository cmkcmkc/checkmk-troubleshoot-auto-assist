Topic cmk-distributed. Use when: Distributed-monitoring problems: remote/slave sites not connecting, "Cannot connect to remote site", livestatus proxy issues, replication/sync failures, distributed activation, changes made on a remote site that the central site does not show or cannot activate, and the Checkmk Relay (2.5+, Ultimate). Use for multi-site setups.

# Distributed monitoring

Signals: "remote site", "central/slave site", "Cannot connect to remote site",
"livestatus proxy", "replication", "sync", "distributed", "relay", "activate changes"
failing on one site, "pending changes that would get lost".

Priority data:
- Which sites and the topology (central + which remotes).
- Connection state: Setup > General > Distributed monitoring screenshot.
- Livestatus reachability between sites (ports; see the Ports doc).
- A support diagnostics dump from the central site and from each affected remote site;
  at least one remote site when several show the same problem (cmk-diagnostics-request).
  For the activation of changes and for changes made on a remote site, both sides matter:
  request both dumps, also when docs or a werk explain the behaviour.

For Relay-specific setups link the relay doc (2.5+, Ultimate only).
