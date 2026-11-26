---
name: cmk-gui-dashboards
description: >-
  Web UI, views, dashboards, graphing and metrics problems: broken/blank dashboards, missing
  or wrong graphs, custom view issues, metric/perfdata not plotting, GUI rendering errors
  (that are not crashes). Use for Monitor/Customize UI and graphing. category = gui.
---

# GUI, views, dashboards & graphing

Signals: "dashboard", "view", "graph", "no metrics", "perfdata", "widget", "GUI shows",
"empty graph", "custom view".

Priority data:
- What exactly is wrong (blank, error, wrong data) and where (which dashboard/view/graph).
- Screenshot of the affected page (see cmk-attachments — transcribe values).
- For missing graphs: is perfdata being produced for that service? (service Details / perfdata).
- Browser console error text if it is a rendering failure.

Distinguish a hard crash (red error page / traceback → cmk-crash-reports) from a rendering or
data-availability issue (this skill).

Common KB (via cmk-references): GUI category, RRD, Check trend missing or incorrect.


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/user_interface.html
- https://docs.checkmk.com/2.3.0/en/views.html
- https://docs.checkmk.com/2.3.0/en/dashboards.html
- https://docs.checkmk.com/2.3.0/en/graphing.html
