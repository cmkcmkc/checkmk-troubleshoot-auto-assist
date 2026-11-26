# URL construction & verify-before-cite

## Documentation (docs.checkmk.com)
- Version path, not /latest/, for feature/behavior/monitoring docs — e.g.
  https://docs.checkmk.com/2.3.0/en/monitoring_azure.html for a 2.3.0 customer.
  (Stable process guides such as support_diagnostics.html may stay on /latest/.)
- Deep-link to the section anchor when one exists, e.g.
  .../monitoring_basics.html#check_period_interval_attempt, not the page root.
- After converting a /latest/ or master result to the version path, WebFetch the version-path
  URL to confirm it exists before emitting. If it 404s, try the page root on that version, then
  fall back to /latest/.

## GitHub source code (related_code)
- Emit a FULL URL, never a bare repo-relative path. A path on its own is not a reference: it
  is unclickable and it hides which version it came from.
  ❌ Don't: "cmk/plugins/aws/constants.py - AWS constants including instance type definitions"
  ✅ Do: "https://github.com/Checkmk/checkmk/blob/release/2.4.0p30/cmk/plugins/aws/constants.py
     - AWS constants including instance type definitions"
- Pair every cited file with its ON-SITE path, so the customer can read it on their own server
  without GitHub. Map `cmk/<rest>` → `$OMD_ROOT/lib/python3/cmk/<rest>`. Give both, GitHub first.
  ✅ Do: https://github.com/Checkmk/checkmk/blob/release/2.4.0p30/cmk/special_agents/agent_aws.py
         $OMD_ROOT/lib/python3/cmk/special_agents/agent_aws.py
- Branch is always `release/<VERSION>` with the customer's FULL version string (e.g. 2.4.0p30) —
  never master, never another version's branch, never the bare repo URL.
  Browse: https://github.com/Checkmk/checkmk/tree/release/<VERSION>
  File:   https://github.com/Checkmk/checkmk/blob/release/<VERSION>/<path>#L<line>
- The branch is reliable; the PATH is NOT reliable from memory. The tree is reorganized between
  versions, so a path you are confident about may only have existed in an older one. VERIFY by
  WebFetching the file on the customer's branch before emitting, and take the line number from
  that fetch. Always search for the customer's specific version — one lookup is cheaper than
  one 404.
  ❌ Don't: cite cmk/utils/aws_constants.py for a 2.4.0p30 customer — it exists on no 2.4 branch;
     those constants live at cmk/plugins/aws/constants.py there.
- Only https://github.com/Checkmk/checkmk is ever valid here — never a fork, mirror, community
  or personal repository, or gist, however directly on-topic it looks. With no check/agent/module
  name to look up (a feature or integration question), search WITHIN the repo:
  `WebSearch site:github.com/Checkmk/checkmk <topic terms>`. An unscoped search is exactly how a
  third-party lookalike gets cited instead of the real repo. Nothing verifiable in
  checkmk/checkmk = omit related_code and describe the component in prose.
- If you cannot verify an exact path+line, link the verified enclosing file or directory on the
  correct branch, or omit and name the component in probable_cause. If the exact patch branch
  404s, fall back to the minor-version branch and note that in internal_summary. A wrong link
  that 404s is worse than no link.

## Werks (related_werks)
- Canonical source: https://checkmk.com/werks . Link a specific werk as
  https://checkmk.com/werk/12345 . In internal_summary the array element is ONLY the digits —
  no "Werk #" prefix, no URL, no fixed_in annotation, nothing else in that string. The formatted
  citation sentence belongs exclusively in reply_to_customer; never copy it into the array.
  ❌ Don't: "related_werks": ["Werk #12345: https://checkmk.com/werk/12345"]
  ✅ Do: "related_werks": ["12345"]
  (A renderer downstream of this array strips non-digit characters to build the customer-facing
  link — feeding it anything but a bare ID corrupts the number it builds, e.g. the id+URL string
  above becomes the id repeated: "1234512345".)
- VERIFY before citing: WebFetch https://checkmk.com/werk/<id> and confirm it resolves — do this
  even for IDs printed by find_werks.py; a stale index entry or a transcription slip is still a
  404. Never emit a werk ID reconstructed from memory instead of read from the index or a fetch.
- In reply_to_customer: "For more details, see Werk #12345: https://checkmk.com/werk/12345".
- Do not use the GitHub .werks directory.

## Integrations catalog (related_plugins_catalog)
- https://checkmk.com/integrations/<slug> . Never guess the slug; confirm it resolves with
  WebFetch. If unsure, link the integrations index or omit.

## Field discipline
KB → related_kb_articles (from kb_index.json only). Docs → the reply inline, or the KB array as
fallback. Werk → related_werks. Code → related_code. Video → related_video. Blog → related_blog.
Catalog → related_plugins_catalog. Exchange → related_plugins_exchange. Never mix sources into
related_kb_articles. Every array must be present; use [] when empty (never omit a field).
