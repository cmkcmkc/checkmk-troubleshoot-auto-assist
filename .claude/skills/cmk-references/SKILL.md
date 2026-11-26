---
name: cmk-references
description: >-
  Find and verify every reference for the internal_summary: KB articles, docs.checkmk.com
  pages, werks, GitHub source, videos, blog posts, integrations catalog, and Exchange
  plugins. This is the single place that OWNS reference gathering — run it on every ticket
  before emitting the reference arrays. It searches each source, verifies URLs resolve,
  and returns [] only after actually looking. Requires the WebSearch and WebFetch tools.
---

# Reference gathering (all sources, one workflow)

You own filling these `internal_summary` arrays: related_kb_articles, related_werks,
related_code, related_video, related_blog, related_plugins_catalog, related_plugins_exchange.
An empty array is legitimate ONLY after you searched and found nothing relevant — not because
you skipped the search. Never invent a URL (see references/url_rules.md).

## Tools required
Most fields are found via LOCAL indexes and need no web tool to search:
- docs / catalog / video / blog → `references/sources_index.json` (Read)
- KB → `references/kb_index.json` (Read)
<!-- - werks → `scripts/find_werks.py` over `references/werks_index.jsonl` (Bash) — version-accurate,
  but still needs one cheap `WebFetch` per ID before citing (Step 3) — the index can go stale. -->
- werks → `references/werks_index.jsonl` (Read)
`WebFetch` also confirms a GitHub file's current line number and every werk ID; `WebSearch` is a
fallback only when a docs/video/blog page isn't in the manifest. So allow `Read,Bash,WebFetch`
(and `WebSearch` for live fallback). With no web tools at all you can still fill docs, KB and
catalog from the local indexes; set related_code AND related_werks to [] rather than cite an
unverified path or ID.

## Step 1 — build the query
From the ticket, extract the concrete search terms an engineer would use: the exact error
string, the component/feature (e.g. "agent controller registration", "activate changes slow"),
the technology (vSphere, Azure, LDAP), and the major version (2.4). Drop filler. You will reuse
these terms across sources.

## Step 2 — look up in the local manifest FIRST (free), then search only the gaps
Read `references/sources_index.json` — a local allowlist of enumerable sources. For each
source, prefer the manifest over a live call:

- Docs: match the ticket's keywords against `docs[].keywords`/`title`. On a hit, build the URL
  from `url_templates.docs` with the customer's version and any anchor. No web call needed. Only
  if nothing matches, fall back to one `WebSearch` `site:docs.checkmk.com <topic>`.
- KB: match the ticket against `references/kb_index.json` by keywords. Build the URL from
  `url_template` + `page_id` (the page-ID resolves without the title slug). No web call.
- Integrations catalog: emit a slug ONLY if it is in `integrations_slugs`. Not present = do not
  emit (omit). Never guess a slug. If the list is empty, run the refresh script (see README).
- Videos / blog: match against `videos[]` / `blog[]`. Fall back to one `site:` search only if
  the ticket strongly implies a video/post exists and the manifest has none.

Reserve LIVE calls only for the tail the local indexes don't cover:
- Werks: use the LOCAL werks index, not WebSearch, to find candidates. 
  <!-- Run
  `python3 scripts/find_werks.py --version <cust_version> --component <comp> --keywords "<error terms>" [--class security] --top 5`
  via Bash.  -->
  It filters to werks that apply to the customer's branch and prints, per werk, the
  exact patch level that carried the fix. Shortlist the IDs whose title/snippet truly explain the
  ticket, then WebFetch each to confirm it resolves before emitting (Step 3) — the lookup is free
  and version-accurate, but that is not a substitute for confirming the link is live. 
  <!-- (Refresh the
  index on a schedule with scripts/refresh_werks.py; if the index is missing, fall back to one
  WebSearch.) -->
- GitHub file+line: look the file up in `references/github_paths.json` under the customer's
  branch by check/agent/module name — do NOT traverse the tree. If there's no name to look up
  (a feature/integration question, not tied to one plugin), run ONE `WebSearch` scoped to
  `site:github.com/Checkmk/checkmk <topic>` — never an open, unscoped search, which is how a
  third-party lookalike repo gets found and mistakenly cited. Then `WebFetch` that one file on
  `release/<VERSION>` — the customer's FULL version — to confirm the path exists THERE and read
  the CURRENT line number. A path that is right for one version is often wrong for the next
  (files move between releases), so never carry a path over from memory or another version.
  Emit the full URL plus the on-site equivalent (`cmk/<rest>` → `$OMD_ROOT/lib/python3/cmk/<rest>`),
  never a bare repo-relative path. If nothing verifiable turns up, link the verified enclosing
  directory or omit — never guess a path, and never substitute a non-Checkmk repository even
  when it looks directly relevant.

Budget: manifest + werks-index + kb-index lookups are free (local Read/Bash). Cap LIVE calls at
~2–4 per ticket (typically one GitHub file fetch, one WebFetch per shortlisted werk ID, maybe one
docs/video fallback). The local lookups keep this cheap; they just no longer skip verification.

See references/sources.md for the per-source detail and references/url_rules.md for URL
construction and the verify-before-cite rule (which still applies to anything found via live
search rather than the manifest).

## Step 3 — verify before emitting
- A URL returned by WebSearch is a real result, so for docs / video / blog / catalog /
  Exchange you may emit it after a light sanity check that the title/snippet matches the topic.
- WebFetch (confirm it resolves) is REQUIRED when you: convert a docs URL to the customer's
  version path (fetch the version-path URL to confirm it exists), cite a GitHub file+line
  (fetch the file on the version branch to confirm the path and read the real line number), cite
  ANY werk ID (fetch checkmk.com/werk/<id> to confirm it resolves 
  — even IDs printed by,
  <!-- find_werks.py, since a stale index entry is still a 404),  -->
  or are unsure a catalog/integrations
  slug exists.
- If verification fails, drop to the parent (docs page root, enclosing directory/file) or omit.
  A 404 is worse than a missing reference.

## Step 4 — route into the right array
Each source has exactly one home. Do not cross-file (KB URLs only in related_kb_articles,
werk IDs only in related_werks, etc.). See references/sources.md for the per-source rules and
references/url_rules.md for URL construction, version paths, and the verify-before-cite rule.

## What "good" looks like
- related_kb_articles: 0–2 entries, from kb_index.json, most-specific first, then a docs URL.
- related_werks: bare IDs of werks that actually explain this behavior/fix; [] is common.
- related_code: only when source code genuinely aids diagnosis. Each entry is a FULL
  github.com/Checkmk/checkmk URL on `release/<customer version>`, path verified on that branch,
  paired with the `$OMD_ROOT/lib/python3/...` equivalent. Never a bare path. [] is common.
- related_video / related_blog: only a page whose topic matches; [] is the norm, not a failure.
- related_plugins_catalog / related_plugins_exchange: only for integration/plugin tickets.

Returning honest [] beats a plausible-looking wrong link every time.
