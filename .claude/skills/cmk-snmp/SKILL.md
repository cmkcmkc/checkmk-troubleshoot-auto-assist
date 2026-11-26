---
name: cmk-snmp
description: >-
  SNMP monitoring problems: missing services, SNMP timeouts, no data, OID/walk/MIB issues,
  interfaces not discovered on switches/routers/network devices. Use for SNMP-based host
  and discovery issues. category = snmp.
---

# SNMP issues

Signals: "SNMP", "no services found", "SNMP timeout", "OID", "walk", "MIB",
"interface not discovered".

Priority data:
- SNMP walk: Monitor > All hosts > host > Check_MK service hamburger > Download SNMP walk.
  Or CLI (site user): `cmk -v --snmpwalk <hostname>` → `~/var/check_mk/snmpwalks/<hostname>`.
- Discovery debug: `cmk --debug -vvI <hostname>`.

How to instruct:
  In the GUI:
    1. Monitor > All hosts > click the host
    2. Hamburger (menu) of the Check_MK service
    3. Download SNMP walk, attach it
  Or, as site user:
    cmk -v --snmpwalk <hostname>

At scale (many devices timing out equally) suspect server-side SNMP fetcher concurrency /
timing rather than a single device — see cmk-performance.

Common KB (via cmk-references): Checks & Agents, Debug false POE SNMP values.


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/snmp.html
