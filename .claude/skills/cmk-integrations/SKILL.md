---
name: cmk-integrations
description: >-
  Connecting Checkmk to external applications: Grafana data source, Prometheus and Datadog
  integration, NagVis maps, ntopng, sending metrics to InfluxDB/Graphite, Nagstamon. Use when
  the issue is the link between Checkmk and a third-party tool. category = other.
---

# External integrations

Signals: "Grafana", "Prometheus", "Datadog", "NagVis", "ntop"/"ntopng", "InfluxDB",
"Graphite", "Nagstamon", "data source".

Priority data:
- Which external tool and direction of data flow (Checkmk as source vs target).
- The connection config on both sides and the exact error.
- For Grafana: the Checkmk data-source plugin version and the site URL/automation secret used.

Common KB (via cmk-references): Grafana, Nagvis. For InfluxDB update errors see the
"cmk.influxdb KeyError during update 2.2.0" article.


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/grafana.html
- https://docs.checkmk.com/2.3.0/en/monitoring_prometheus.html
- https://docs.checkmk.com/2.3.0/en/integrating_datadog.html
- https://docs.checkmk.com/2.3.0/en/nagvis.html
- https://docs.checkmk.com/2.3.0/en/metrics_exporter.html
