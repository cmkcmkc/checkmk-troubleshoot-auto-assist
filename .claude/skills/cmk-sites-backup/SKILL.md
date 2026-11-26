---
name: cmk-sites-backup
description: >-
  Site administration and platform problems: omd site operations (create/start/stop),
  site services under the hood, backup & restore, licensing/registration, MKP extension
  packages, disk/"no space left", Apache/omd service start failures. Use for site-level and
  backup/licensing/MKP tickets. category = other.
---

# Sites, backup, licensing & MKPs

Signals: "omd", "site won't start", "backup", "restore", "license"/"registration", "MKP",
"extension package", "no space left", "apache not starting", "omd.service".

Priority data:
- `omd status` and the failing service; relevant startup error text.
- For backup/restore: the backup config/target and the exact error.
- For licensing: edition + registration state (see cmk-version-lifecycle for edition names).
- For MKPs: `mkp list` and which package misbehaves.

Common KB (via cmk-references): Licensing & Customer Portal, "no space left on device",
"omd.service exited status=2 INVALIDARGUMENT", Apache service not starting,
Error running automation call restart.


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/omd_basics.html
- https://docs.checkmk.com/2.3.0/en/cmk_processes.html
- https://docs.checkmk.com/2.3.0/en/backup.html
- https://docs.checkmk.com/2.3.0/en/license.html
- https://docs.checkmk.com/2.3.0/en/mkps.html
