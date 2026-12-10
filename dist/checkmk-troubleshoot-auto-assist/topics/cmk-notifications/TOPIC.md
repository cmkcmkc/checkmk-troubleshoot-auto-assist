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

Checkmk Cloud (SaaS): an email to an arbitrary address, one that is not a Checkmk user, is
not supported. To reach people outside the customer's users, suggest another notification
method: the section "Notification scripts" of
https://docs.checkmk.com/saas/en/notifications.html lists them (Slack, Microsoft Teams,
PagerDuty and more), and "Only the notification methods that can be addressed from a cloud
environment are provided" (https://docs.checkmk.com/saas/en/cce.html, "Functions
implemented differently"). The Checkmk Cloud User Guide does not state the restriction: its
notification rules page still describes "Explicit email addresses". So a reply that rests
on it is a hand-off (rule 6), with this answer in the draft reply.
