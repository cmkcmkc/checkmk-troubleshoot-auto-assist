Topic cmk-sites-backup. Use when: Site administration and platform problems: omd site operations (create/start/stop), site services under the hood, backup & restore, licensing/registration, MKP extension packages, disk/"no space left", Apache/omd service start failures, and HTTPS and the certificate of the web interface ("Not secure", SANs, certificate chain). Use for site-level, backup/licensing/MKP and web-interface certificate tickets.

# Sites, backup, licensing & MKPs

Signals: "omd", "site won't start", "backup", "restore", "license"/"registration", "MKP",
"extension package", "no space left", "apache not starting", "omd.service", "HTTPS",
"certificate", "SAN", "Not secure", "SSL".

Priority data:
- `omd status` and the failing service; relevant startup error text.
- For backup/restore: the backup config/target and the exact error.
- For licensing: edition + registration state (see cmk-version-lifecycle for edition names).
- For MKPs: which package misbehaves (`mkp list` is in a default dump).
- For HTTPS and the web interface's certificate: `WEB-TLS-CHECK` (cmk-data-gathering), and
  `WEB-TLS-BROWSER` if the ticket does not show the browser's reason. On a package
  installation the operating system's Apache serves HTTPS, outside the site, so a support
  diagnostics dump does not show it.
