Topic cmk-crash-reports. Use when: Handle crashes, tracebacks, red error pages and "Got invalid data": how to detect an already-attached crash report and how to request one otherwise. Use whenever a ticket mentions a crash, exception, traceback or Python error page.

# Crash reports

Request when the ticket mentions crashes, tracebacks, red error pages, or "Got invalid data".

## A crash report is not a support diagnostics dump
- Crash report: a file named `Checkmk_Crash*.tar.gz`, downloaded from one crash entry in
  the Checkmk GUI. It contains `crash.info`: the exception type and value, the traceback,
  the Checkmk version, edition and OS, and details of the crashed component.
- Support diagnostics dump (sddump): a different file, whose name contains `sddump`. A dump
  created with the GUI's default ticks (the "Crash Reports" item) also holds the LATEST
  crash report of each type, nested as `var/check_mk/crashes/<type>/<crash-id>.tar.gz`,
  each with its `crash.info`. A dump created on the command line without
  `--checkmk-crashes` holds none.
- When you ask for a crash report, never point to the support diagnostics guide.

First check attachments (also see cmk-attachments):
- Filenames starting with "Checkmk_Crash" or "crash_report", or a .tar.gz the customer calls a
  crash report. If present: do NOT request another — acknowledge and analyze.
- An attached sddump: look in its `var/check_mk/crashes/` folder first. If the crash in
  question is there (same crash ID, or the time the customer reported), analyze it and do
  not request it again. If it is not there, or an older crash was overwritten by a newer
  one of the same type, request the crash report file.

If none attached, request:
  Please download the relevant crash report from your Checkmk GUI:
    Monitor > System > Crash reports
  Find the crash entry matching the time of the error, click it, and download the crash report
  file (filename starts with "Checkmk_Crash"). Attach the .tar.gz to this ticket.

If the customer attached a screenshot of the traceback (not the file), acknowledge it. If the
visible traceback identifies the cause on its own (for example, it matches a verified werk
for the customer's exact version), answer from it. Otherwise request the .tar.gz: it carries
the parameters and agent data that a screenshot leaves out. Do not suggest a fix from a
partial traceback.
