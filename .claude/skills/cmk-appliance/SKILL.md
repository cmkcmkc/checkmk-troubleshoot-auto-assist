---
name: cmk-appliance
description: >-
  Checkmk virtual/physical appliance (CMA) problems: appliance web-conf (nabu), firmware
  updates, appliance backup, appliance cluster/HA, device access, and appliance OS/kernel
  questions. Use for CMA-specific tickets. Remember the appliance OS base is derived from
  firmware — see cmk-version-lifecycle. category = other.
---

# Checkmk appliance (CMA)

Signals: "appliance", "CMA", "virt1", "rack", "firmware", "web conf"/"cmaslave",
"appliance cluster", "physical appliance".

Priority data:
- Firmware version (this also fixes the Debian base — see cmk-version-lifecycle; do NOT ask
  for OS/kernel on an appliance).
- The appliance configuration area involved (Device settings / firmware / backup / cluster).
- For firmware/OS/kernel CVE questions route to cmk-cve-advisory (appliance patched via
  firmware, never apt).

Common KB (via cmk-references): Appliance category.


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/latest/en/appliance_usage.html
- https://docs.checkmk.com/latest/en/appliance_install_virt1.html
- https://docs.checkmk.com/latest/en/appliance_backup.html
- https://docs.checkmk.com/latest/en/appliance_cluster.html
- https://docs.checkmk.com/latest/en/appliance_rack_config.html
