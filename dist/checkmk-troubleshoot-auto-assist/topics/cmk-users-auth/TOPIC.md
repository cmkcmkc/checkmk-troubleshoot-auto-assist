Topic cmk-users-auth. Use when: Authentication, users, roles and permissions problems: LDAP/Active Directory sync, SAML/Kerberos single sign-on, login failures, role/permission issues, contact groups, certificates for auth. Use for identity, login and access-control tickets.

# Users, roles & authentication

Signals: "LDAP", "Active Directory"/"AD", "SAML", "SSO", "Kerberos", "login failed",
"cannot log in", "permission", "role", "contact group", "certificate" (auth context).

Priority data:
- Which auth method and the connection config (screenshot, redact secrets).
- Exact error at login and relevant log (`~/var/log/web.log`, in a default dump).
- For LDAP: the sync test result (Setup > Users > LDAP connection > test).
- Hypotheses to test, not to suggest blind: for SAML, IdP metadata mismatch and clock skew;
  for LDAPS, certificate trust. Name one only when the error text or a log shows it.

Common KB (via cmk-references): Security category, LDAPS certificate issues, Azure SAML
authentication failure, "incompatible user IDs".

## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/wato_user.html
- https://docs.checkmk.com/2.3.0/en/ldap.html
- https://docs.checkmk.com/latest/en/saml.html
- https://docs.checkmk.com/latest/en/kerberos.html
- https://docs.checkmk.com/latest/en/certificates.html
