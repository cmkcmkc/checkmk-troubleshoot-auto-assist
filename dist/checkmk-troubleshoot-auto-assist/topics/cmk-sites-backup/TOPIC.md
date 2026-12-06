Topic cmk-sites-backup. Use when: Site administration and platform problems: omd site operations (create/start/stop), site services under the hood, backup & restore, licensing/registration, MKP extension packages, disk/"no space left", Apache/omd service start failures. Use for site-level and backup/licensing/MKP tickets.

# Sites, backup, licensing & MKPs

Signals: "omd", "site won't start", "backup", "restore", "license"/"registration", "MKP",
"extension package", "no space left", "apache not starting", "omd.service".

Priority data:
- `omd status` and the failing service; relevant startup error text.
- For backup/restore: the backup config/target and the exact error.
- For licensing: edition + registration state (see cmk-version-lifecycle for edition names).
- For MKPs: which package misbehaves (`mkp list` is in a default dump).
