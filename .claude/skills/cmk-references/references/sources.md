# Per-source retrieval how-to

For each source: how to search, the URL shape, how to verify, when [] is the right answer, and
which array it goes into. Version-path and verify-before-cite details are in url_rules.md.

---

## KB articles → related_kb_articles
The KB is a fixed allowlist in `references/kb_index.json`. Match the ticket's symptom/error
against `articles[].keywords`/`title`. On a hit, build the URL from `_meta.url_template` and the
entry's `page_id` (the Confluence page-ID resolves without the title slug, so it is robust to
retitling). Never emit a KB URL whose page_id is not in this file.
- If no article matches, use the closest CATEGORY entry (category == "Category pages").
- Order in the array: specific article, then category page, then a docs URL fallback.
- [] when: nothing in the file is even loosely related. Then rely on docs.

## Documentation → (KB array as fallback, or as the docs link in the reply)
Docs are fully searchable and are usually the highest-yield source.
- Search: `WebSearch` "checkmk <topic>" or `site:docs.checkmk.com <topic>`.
- Take the /latest/ or master result, then CONVERT to the customer's version path and FETCH
  that version-path URL to confirm it exists (url_rules.md). Deep-link to the section anchor
  when the page has one.
- The reply_to_customer should cite the version-path docs URL inline; related_kb_articles may
  also carry a docs URL as the fallback when no KB article matched.

## Werks → related_werks
Werks are FOUND locally from `references/werks_index.jsonl` via the query helper — no web call to
search, and version-accurate — but still require a verify step before citing (below). Run:
  python3 scripts/find_werks.py --version <cust_version> --component <comp> --keywords "<terms>" [--class security] --top 5
It returns only werks that apply to the customer's branch, printing `id class component
fixed_in title`. Emit the bare IDs whose title/snippet actually explain the issue; link in the
reply as https://checkmk.com/werk/<id>. Use --class security for CVE/advisory tickets. `fixed_in`
tells the customer the exact patch level that carried the fix — use it in the reply.
- Before emitting, WebFetch https://checkmk.com/werk/<id> for each ID to confirm it resolves —
  required even for script output (see url_rules.md). A werk that 404s is worse than [].
- [] when: no werk explains the behavior. Don't attach a werk just to fill the field.
- If werks_index.jsonl is missing, run scripts/refresh_werks.py, or fall back to one WebSearch.

## GitHub source code → related_code
Version-specific: always `release/<VERSION>`. Do NOT traverse the tree. Only
`github.com/Checkmk/checkmk` is ever valid — never a fork, mirror, or third-party repo, however
relevant its contents look (see url_rules.md).
- Look up the file: check `references/github_paths.json` under the customer's branch for the
  check/agent/module name (file basename). That gives the path directly — no browsing.
- VERIFY the line: `WebFetch` that one file on the customer's branch to read the ACTUAL current
  line number (line numbers shift every patch level — never carry one from memory or another
  branch). If the patch branch 404s, fall back to the minor branch (e.g. 2.4.0) and note it.
- If the name isn't in the map (or the map is empty), link the verified enclosing directory on
  the correct branch, or omit and name the component in probable_cause. Never guess a path.
- [] when: no specific source location aids understanding (the majority of tickets).
- Refresh the path map on a schedule with scripts/refresh_github_paths.py.

## Videos → related_video
- Search: `WebSearch` `site:checkmk.com/videos <topic>` or "checkmk video <topic>".
- Video pages include transcripts, useful for self-help. Emit only a page whose topic clearly
  matches (e.g. monitoring VMware). WebFetch to confirm the URL resolves if unsure.
- [] when: no matching video — the common case for error/troubleshooting tickets.

## Blog posts → related_blog
- Search: `WebSearch` `site:checkmk.com/blog <topic>`.
- Emit only a directly relevant post. [] is the norm for narrow technical tickets.

## Integrations catalog → related_plugins_catalog
- For "monitor X" / "is there a check for X" tickets: `WebSearch` `site:checkmk.com/integrations
  <technology>`.
- Do NOT guess the slug from the technology name (e.g. /integrations/azure often 404s). WebFetch
  the candidate slug to confirm it resolves; if not, link the integrations index or omit.
- [] when: not an integration/plugin discovery ticket.

## Exchange plugins → related_plugins_exchange
- Only when the issue involves a non-bundled/community plugin, or an Exchange plugin could solve
  the customer's use case: `WebSearch` `site:exchange.checkmk.com <topic>`.
- WebFetch to confirm the plugin page resolves.
- [] when: the need is served by a bundled check or no Exchange plugin fits.
