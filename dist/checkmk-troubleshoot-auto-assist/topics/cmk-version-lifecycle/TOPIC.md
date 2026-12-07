Topic cmk-version-lifecycle. Use when: Determine a Checkmk version's lifecycle status (active / passive maintenance / EOL), produce the right upgrade wording, map version-specific feature availability, and map appliance (CMA) firmware to its Debian base. Use on every ticket to decide whether the reply needs a lifecycle notice and which features the customer's version has.

# Version lifecycle, features & appliance base

## Lifecycle status: read it each time, never from memory

The status of a major version changes with the date, so these skills keep no list of it.
Each time, read the table "Product lifecycle of stable versions" on
https://docs.checkmk.com/latest/en/cmk_versions.html#support_periods, find the customer's
major version (2.4.0 for 2.4.0p30) and compare today's date with its dates:
- Active maintenance: today is before "End of active maintenance". The version gets bug
  fixes and security patches. No notice.
- Passive maintenance: after the end of active maintenance, but before "End of passive
  maintenance". It gets critical security fixes only; the customer should plan an upgrade.
  Only versions up to 2.3.0 have a passive phase; from 2.4.0 the table shows n/a.
- End of life (EOL): after the end of passive maintenance; after the end of active
  maintenance when the table shows no passive date (n/a); or a version older than every
  version in the table. No updates at all; the customer should upgrade as soon as possible.
A status given with the request (an automation may add it, read from that page today)
counts as read: use it as given. Without web access and without a given status, or for a
version the table does not make clear (for example one newer than every listed version):
no lifecycle notice.

Place any lifecycle paragraph near the END of the reply, after the solution or the data
request.

The lifecycle paragraph is a factual notice, not a fix. Never present an upgrade as the
solution to the reported problem unless a verified werk for the customer's branch names the
patch level that fixes it (see cmk-references).

Passive-maintenance wording:
  We also noticed that your Checkmk version (X.Y.Z) is currently in passive maintenance, which
  means it only receives critical security fixes. We recommend planning an upgrade to a version
  under active maintenance to benefit from the latest bug fixes, security patches and features.
  You can find the version lifecycle overview here:
  https://docs.checkmk.com/latest/en/cmk_versions.html

EOL wording:
  Important: Your Checkmk version (X.Y.Z) has reached end-of-life and no longer receives any
  updates, including security patches. We strongly recommend upgrading to a supported version as
  soon as possible. You can find the version lifecycle overview and upgrade guidance here:
  https://docs.checkmk.com/latest/en/cmk_versions.html

## Version-specific features
| Feature | From | Notes |
|---|---|---|
| Agent Controller (cmk-agent-ctl) | 2.1.0 | TLS registration, push/pull modes |
| cmk-agent-ctl dump | 2.1.0 | |
| Support diagnostics | 2.0.0 | GUI-based collection |
| Kubernetes special agent | 2.1.0 | Helm chart collector |
| Push-mode agents | 2.2.0 | cloud/NAT hosts |
| VCR traces for special agents | 2.2.0 | record/replay API calls |
| New special agent framework (Pydantic v2) | 2.3.0 | VersionedEndpoint pattern |
| Checkmk Relay | 2.5.0 | Ultimate only; SNMP/special-agent via relay for unreachable devices |
| Revamped OpenTelemetry + new metrics backend | 2.5.0 | Ultimate only |
| Podman monitoring | 2.5.0 | |

Editions, with their codes up to 2.4 and from 2.5 (source: cmk/ccc/version.py; the new names
appear from 2.4):
| Edition | Former name | Code up to 2.4 | Code from 2.5 |
|---|---|---|---|
| Checkmk Community | Raw | cre | community |
| Checkmk Pro | Enterprise | cee | pro |
| Checkmk Ultimate | Cloud (self-hosted) | cce | ultimate |
| Checkmk Ultimate with Multi-Tenancy | MSP (managed) | cme | ultimatemt |
| Checkmk Cloud (SaaS) | - | cse | cloud |
"Cloud" is ambiguous: up to 2.3 it names the self-hosted edition, now Ultimate; from 2.4 it
names the SaaS. Each edition includes the features of the ones above it in this table, except
that Cloud (the SaaS) builds on Ultimate, not on Ultimate with Multi-Tenancy.

## Appliance (CMA) OS base — derive, don't ask
The appliance runs a fixed Debian base tied to firmware. Do NOT ask for OS/kernel on an appliance.
| Firmware | Debian base | Ref |
|---|---|---|
| 1.7.x | bookworm | werk #9548 |
| 1.6.x | buster (EOL) | werk #9548 |
Any appliance on a currently-supported 2.x is firmware 1.7.x (bookworm). OS/kernel is updated
only via appliance firmware, never apt. If the mapping may be stale: https://checkmk.com/werks?product=cma
