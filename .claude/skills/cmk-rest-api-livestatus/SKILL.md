---
name: cmk-rest-api-livestatus
description: >-
  Automation-interface problems: the Checkmk REST API (auth, endpoints, error codes,
  automation user) and Livestatus queries (LQL, livestatus port/socket, permissions). Use
  for API/automation and Livestatus tickets. category = other.
---

# REST API & Livestatus

Signals: "REST API", "API 401/403/400", "automation user", "automation secret",
"livestatus", "LQL", "GET hosts", "query".

Priority data:
- The exact request (method, endpoint/URL, headers minus secrets) and the full response
  status + body.
- For automation: how the automation user/secret is configured.
- For Livestatus: the exact LQL query and how it is issued (local socket vs proxy).

Point customers to the interactive REST API docs at `<site>/check_mk/api/doc/` for their
version, plus the version-path rest_api.html.

Common KB (via cmk-references): Livestatus.


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/rest_api.html
- https://docs.checkmk.com/2.3.0/en/livestatus.html
- https://docs.checkmk.com/2.3.0/en/livestatus_references.html
- https://docs.checkmk.com/latest/en/apis_intro.html
