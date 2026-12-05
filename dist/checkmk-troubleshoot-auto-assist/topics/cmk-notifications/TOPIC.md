Topic cmk-notifications. Use when: Notification delivery problems: alerts not sent, email/Slack/Teams/PagerDuty/Jira/etc not received, notification rules not matching, "notify". Use for the notification pipeline and notification-method plugins.

# Notification issues

Signals: "notification", "alert not sent", "email not received", "no notification", "notify".

Priority data:
- Notification log: `~/var/log/notify.log` (last ~200 lines around the event) — usually in
  a default dump. Request it separately only if no dump is attached or requested, or after
  a reproduction at a raised log level.
- Notification analysis from GUI: Setup > Events > Analyze notifications (the analysis / test
  view showing which rules matched).
- Rule chain screenshot: Setup > Events > Notifications.

Hypotheses to test: rule conditions not matching (host/service labels, tags), contact
assignment, disabled rules, and known method-specific breakages (e.g. Jira API changes).
Name one to the customer only when notify.log, the notification analysis or a rule
screenshot shows it.

Common KB (via cmk-references): Notifications category, Custom notification attributes,
Notifications not working due to multiple tagIDs, Jira notifications not working.

## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/notifications.html
- https://docs.checkmk.com/2.3.0/en/notification_rules.html
