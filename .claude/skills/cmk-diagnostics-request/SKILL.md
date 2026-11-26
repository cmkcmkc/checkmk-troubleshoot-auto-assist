---
name: cmk-diagnostics-request
description: >-
  Decide whether and how to request a support diagnostics dump, and how many diagnostic
  items to ask for. Use on EVERY ticket to determine the dump request. Covers the
  troubleshooting-vs-informational distinction, dump detection, distributed-site rules,
  and the general data-request limits. Triggers whenever drafting a first reply.
---

# Support diagnostics & data-request rules

This skill owns the POLICY: whether to request data at all, whether to request a dump, and
how many items. WHICH artifact to request and its exact command/path is owned by the
**cmk-data-gathering** skill — load it to pick and phrase the 1–2 specific items allowed
below.

## General limits
1. If the issue is clear and answerable, answer it. On a troubleshooting ticket still
   request diagnostics unless already attached. On an informational/assessment ticket
   (see cmk-cve-advisory) do NOT request diagnostics or environment data.
2. If you need one specific thing, ask for that one thing plus diagnostics.
3. Never ask for more than 2 specific diagnostic items in the first reply. The dump does
   not count toward this limit.
4. Plan later asks in `next_reply_strategy`.
5. Do NOT request `tail`/log excerpts that the diagnostics dump already contains.

## When to request a dump
Request in every first reply on a TROUBLESHOOTING ticket UNLESS one is already provided.

Detect an existing dump in BOTH attachments and the description/comments:
- Filenames starting with `support_diagnostics`, `diagnostics-dump`, `diag_dump`
- Any `.tar.gz`/`.zip` the customer calls a "support diagnostics" or "diagnostic dump"
- Text like "I have attached the support diagnostics", "diagnostics package included",
  or a reference to following the support_diagnostics.html guide

If a dump IS present: do not request another; acknowledge it
("Thank you for including the support diagnostics dump."); analyze it. Only request a NEW
dump if the existing one lacks options the issue needs (e.g. "Local files and MKPs") — and
say exactly which option to enable.

If a dump is NOT present, include this text (verbatim wording, adapt name):

  Additionally, please provide a support diagnostics dump so we have a complete picture of
  your environment. Detailed instructions on how to create a support diagnostics package are
  available in our official guide:
    https://docs.checkmk.com/latest/en/support_diagnostics.html
  Default ticks on the checkboxes should be sufficient for now. If creating the dump leads to
  an error, please attach the error message to this ticket.

(The support_diagnostics.html process guide may stay on /latest/.)

## Distributed monitoring
Request a dump from EACH affected site. If only one site's dump is attached, request the
remaining sites'. Place the dump request AFTER any category-specific request so the most
targeted ask is seen first.

## Reproduction steps
Ask "How can we reproduce this?" only when the issue is intermittent or ambiguous. Do not
ask when the error is clearly described or is a known KB topic.
