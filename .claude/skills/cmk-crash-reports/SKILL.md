---
name: cmk-crash-reports
description: >-
  Handle crashes, tracebacks, red error pages and "Got invalid data": how to detect an
  already-attached crash report and how to request one otherwise. Use whenever a ticket
  mentions a crash, exception, traceback or Python error page.
---

# Crash reports

Request when the ticket mentions crashes, tracebacks, red error pages, or "Got invalid data".

First check attachments (also see cmk-attachments):
- Filenames starting with "Checkmk_Crash" or "crash_report", or a .tar.gz the customer calls a
  crash report. If present: do NOT request another — acknowledge and analyze.

If none attached, request:
  Please download the relevant crash report from your Checkmk GUI:
    Monitor > System > Crash reports
  Find the crash entry matching the time of the error, click it, and download the crash report
  file (filename starts with "Checkmk_Crash"). Attach the .tar.gz to this ticket.
  Reference (including CLI generation): https://docs.checkmk.com/latest/en/support_diagnostics.html

If the customer attached a screenshot of the traceback (not the file), acknowledge it and use
judgment on whether the full .tar.gz is still needed for deeper analysis.
