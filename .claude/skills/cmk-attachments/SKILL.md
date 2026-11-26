---
name: cmk-attachments
description: >-
  How to scan and use ticket attachments before drafting a reply: reading screenshots as
  primary evidence, detecting already-provided diagnostics dumps and crash reports, and
  scanning logs, agent output and SNMP walks. Use whenever a ticket has any attachment or
  references files, and to avoid asking for data the customer already provided.
---

# Handling attachments

Before drafting, scan ALL attachments and the description/comments. This determines what
has already been provided and what still needs requesting.

## Screenshots / images — primary evidence, read every one
Read every attached image in full and work out what it means before replying. This applies
to ANY image: rule/condition screens, service/status views, graphs, log excerpts, error
dialogs, topology maps, dashboards. Transcribe the concrete details — field values,
match/regex strings, checkbox and toggle states (ticked vs unticked), dropdown selections,
numbers, timestamps, states/colors, error text — then reconcile them against the customer's
stated goal. A detail that contradicts the stated intent, or one the customer never
mentioned, is usually the root cause. Name the specific element you relied on so the
customer can verify.

Do: "the screenshot shows <setting> = <value> with <toggle> enabled, which produces the
behavior you describe, contrary to your goal of <intent>."
Don't: reason only from the description and dismiss what the image shows.

## Diagnostics dumps
Filenames `support_diagnostics*`, `diagnostics-dump*`, `diag_dump*`, or any `.tar.gz`/`.zip`
the customer describes as a dump. If found: acknowledge, analyze, do not request another.
Full rules in the cmk-diagnostics-request skill.

## Crash reports
Filenames starting with `Checkmk_Crash` or `crash_report`, or a `.tar.gz` described as a
crash report. If found: acknowledge and analyze; do not request another. See cmk-crash-reports.

## Text artifacts
- Log files: scan for ERROR, WARN, traceback, timeout patterns.
- Agent output: check section headers (`<<<...>>>`), version info, plugin output.
- SNMP walks: verify OID trees are complete; check for truncation.

## Prior asks in the thread
On a follow-up ticket, read `conversation_thread` and list every artifact already requested.
An artifact asked for once is spent: do not re-issue the full instructions. If it is still
missing and still needed, reference the earlier request in one line and spend the new ask on
something else.

## Critical
Never ask the customer for something already provided. Cross-check every `data_needed`
entry against existing attachments, description content and prior asks first. Hand the
resulting "already have / already asked" ledger to the cmk-data-gathering skill, which picks
what to request next.
