Topic cmk-appliance. Use when: Checkmk virtual/physical appliance (CMA) problems: appliance web-conf (nabu), firmware updates, appliance backup, appliance cluster/HA, device access, the appliance's own support diagnostics, and appliance OS/kernel questions. Use for CMA-specific tickets. Remember the appliance OS base is derived from firmware — see cmk-version-lifecycle.

# Checkmk appliance (CMA)

Signals: "appliance", "CMA", "virt1", "rack", "firmware", "web conf"/"cmaslave",
"appliance cluster", "physical appliance".

Priority data:
- Firmware version (this also fixes the Debian base — see cmk-version-lifecycle; do NOT ask
  for OS/kernel on an appliance).
- The appliance configuration area involved (Device settings / firmware / backup / cluster).
- The appliance's own support diagnostics (`CMA-DUMP`) whenever the device may be involved,
  performance included; the site dump as well when a site may be. They are separate files
  (cmk-diagnostics-request, "The appliance's own support diagnostics").
- For firmware/OS/kernel CVE questions route to cmk-cve-advisory (appliance patched via
  firmware, never apt).
