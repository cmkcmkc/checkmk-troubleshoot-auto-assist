---
name: cmk-users-auth
description: >-
  Authentication, users, roles and permissions problems: LDAP/Active Directory sync,
  SAML/Kerberos single sign-on, login failures, role/permission issues, contact groups,
  certificates for auth. Use for identity, login and access-control tickets. category = other.
---

# Users, roles & authentication

Signals: "LDAP", "Active Directory"/"AD", "SAML", "SSO", "Kerberos", "login failed",
"cannot log in", "permission", "role", "contact group", "certificate" (auth context).

Priority data:
- Which auth method and the connection config (screenshot, redact secrets).
- Exact error at login and relevant log (`~/var/log/web.log`, usually in the dump).
- For LDAP: the sync test result (Setup > Users > LDAP connection > test).
- For SAML: IdP metadata mismatch and clock skew; for LDAPS: certificate trust.

Common KB (via cmk-references): Security category, LDAPS certificate issues, Azure SAML
authentication failure, "incompatible user IDs".


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/wato_user.html
- https://docs.checkmk.com/2.3.0/en/ldap.html
- https://docs.checkmk.com/latest/en/saml.html
- https://docs.checkmk.com/latest/en/kerberos.html
- https://docs.checkmk.com/latest/en/certificates.html
