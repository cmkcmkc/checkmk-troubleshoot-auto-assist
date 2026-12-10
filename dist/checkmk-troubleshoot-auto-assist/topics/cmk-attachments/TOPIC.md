Topic cmk-attachments. Use when: How to scan and use ticket attachments before writing a reply: reading screenshots as primary evidence, telling support diagnostics dumps (sddump) and crash reports (Checkmk_Crash, with crash.info) apart, and scanning logs, agent output and SNMP walks. Use whenever a ticket has any attachment or references files, and to avoid asking for data the customer already provided.

# Handling attachments

Before writing, scan ALL attachments and the description/comments. This determines what
has already been provided and what still needs requesting.

## Screenshots / images — primary evidence, read every one
Read every attached image in full and work out what it means before replying. This applies
to ANY image: rule/condition screens, service/status views, graphs, log excerpts, error
dialogs, topology maps, dashboards. Transcribe the concrete details — field values,
match/regex strings, checkbox and toggle states (ticked vs unticked), dropdown selections,
numbers, timestamps, states/colors, error text — then reconcile them against the customer's
stated goal. A detail that contradicts the stated intent, or one the customer never
mentioned, is the first candidate for the root cause. Present it as the cause only when it
explains the whole symptom (reply rules 2 and 3 above); otherwise use it to
choose the next data request. Name the specific element you relied on so the customer can
verify.

Do: "the screenshot shows <setting> = <value> with <toggle> enabled, which produces the
behavior you describe, contrary to your goal of <intent>."
Don't: reason only from the description and dismiss what the image shows.

Screenshots of a terminal, a file listing or a log are data, not decoration. Read every
line:
- File listings (`ls -l`, `ll`): each name, type (directory or file), owner, permissions,
  size and date. Note what is present and, against the customer's description or a second
  listing, what is missing.
- Two images of a working and a failing system: list the differences line by line. The
  difference is usually the finding.
- Dates and times: order them into a timeline. The oldest entry shows when something was
  first written; entries older than the event that should have created them show that
  something else wrote them first.
- Prompts and paths show the site name, the user and the platform (for example a container
  shell). Use them; never ask for what an image already shows.
Put what you found into the reply, quoted with the image it comes from ("Your second
screenshot shows ..."). If an image explains the problem together with a platform fact,
that is evidence for a SOLUTION or PARTIAL reply, not a reason to ask for more data.

## Two different archives: support diagnostics dump vs crash report
| | Support diagnostics dump (sddump) | Crash report |
|---|---|---|
| File name | contains `sddump`, usually `sddump*.tar.gz`; customers may rename it, so match `sddump` anywhere in the name, in any case | starts with `Checkmk_Crash`, `.tar.gz` |
| Created in | Setup > Maintenance > Support diagnostics, for the whole site | the GUI entry of one crash |
| Contains `crash.info` | not at its top level; a dump made with the GUI's default ticks holds the latest crash report of each type under `var/check_mk/crashes/<type>/` | yes, for one specific crash |
| Rules | cmk-diagnostics-request | cmk-crash-reports |

Never call one by the other's name. An attached crash report does not count as the dump.
An attached sddump answers a crash-report request only if its crashes folder holds the
crash in question (match the crash ID or time); otherwise request the crash report file.
What else the dump contains: see cmk-diagnostics-request.

## Support diagnostics dumps (sddump)
A file whose name contains `sddump`, a `.tar.gz` the customer calls a support diagnostics
dump, or an archive with the dump's files (general.json next to file_size.csv). If found:
acknowledge it, do not request another, and read it together with the description and the
other attachments (see cmk-diagnostics-request). If the attachment list says a dump was not
read, follow "An attached dump you cannot read" in cmk-diagnostics-request.

## Crash reports
Filenames starting with `Checkmk_Crash` or `crash_report`, or a `.tar.gz` described as a
crash report. If found: acknowledge and analyze; do not request another. See cmk-crash-reports.

## Text artifacts
- Log files: scan for ERROR, WARN, traceback, timeout patterns.
- Agent output: check section headers (`<<<...>>>`), version info, plugin output.
- SNMP walks: verify OID trees are complete; check for truncation.
- An exported event or record (a Windows event as text or XML, a JSON object): read every
  field, not only the message, and say what each one that bears on the problem shows: its
  record number, its time in UTC next to the local time, its level, its codes. A field can
  contradict the customer's words: a Windows Event ID 41 with BugcheckCode 0, all
  BugcheckParameters 0x0 and PowerButtonTimestamp 0 records no stop error, which Microsoft
  lists for an interrupted power supply (as when the host of a VM fails), even if the
  customer calls it a blue screen (Microsoft Learn, "Event ID 41 The system has rebooted
  without cleanly shutting down first").

## Archives and partial content
- A crash report (`Checkmk_Crash*.tar.gz`) contains `crash.info`, a JSON file with the
  exception type and value (`exc_type`, `exc_value`), the traceback (`exc_traceback`), the
  Checkmk version, edition and OS, and details of the crashed component. Read it first.
  Its `local_vars` field holds the crashed function's variables in base64; you may see them
  decoded, as a separate file named `crash.info local_vars (decoded)`. They show the values
  that led to the exception (the host, the section data, the parameters).
  In an sddump, crash reports are nested archives under `var/check_mk/crashes/<type>/`.
- You may see an archive or a long file only in part: a file list, selected files, or the
  start, the error lines and the end of a log. Work only from what is shown and never assume
  what a left-out part contains. If the cause depends on it, ask for that specific file or
  log section.
- In such an excerpt, error lines that differ only in numbers (timestamps, IDs) may be shown
  once, followed by `[N similar lines]`. Quote the line as shown and say that the log holds
  N lines like it; do not claim that one identical message repeats N times.
- An attachment you cannot open still counts as provided: do not ask for the same file again.

## Prior asks in the thread
On a follow-up ticket, read the earlier messages and list every artifact already requested.
An artifact asked for once is spent: do not re-issue the full instructions. If it is still
missing and still needed, reference the earlier request in one line and spend the new ask on
something else.

## Critical
Never ask the customer for something already provided. Cross-check every item you plan to
request against existing attachments, description content and prior asks first. Hand the
resulting "already have / already asked" ledger to the cmk-data-gathering skill, which picks
what to request next.
