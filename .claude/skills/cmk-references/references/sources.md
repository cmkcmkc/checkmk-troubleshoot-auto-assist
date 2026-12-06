# Per-source retrieval how-to

For each source: how to find it, the URL shape, how to verify it, and when to cite nothing.
URL shapes and verify-before-cite details are in url_rules.md. "With web access" means you
can search or open web pages; without it, use only the local indexes.

---

## KB articles
Live only, no local list: see "KB articles" in SKILL.md.
- Given with the request: copy the URL exactly as given.
- With web access: search `site:checkmk.atlassian.net/wiki/spaces/KB <terms>`, open the page,
  and take a section anchor only from the page's table of contents.
- Without either: no KB link.
- Only a section that solves the problem or gives the steps for requested data; never a
  category page or the KB home page. Otherwise cite nothing.

## Documentation (docs.checkmk.com)
Live only, no local list: see "Docs" in SKILL.md.
- Always the latest User Guide, https://docs.checkmk.com/latest/en/ (saas/en/ for Checkmk
  Cloud), whatever the customer's version; never a version path or another language.
- Given with the request: copy the URL exactly as given.
- With web access: search `site:docs.checkmk.com/latest/en <topic>`, open the page, and take
  a section anchor only from its "On this page" table of contents.
- Without either: no docs link, except the support diagnostics guide and the version
  lifecycle overview that the skills write out.
- Only a page or section that answers the question, documents the feature the reply relies
  on, or gives the steps for requested data. Otherwise cite nothing.

## Werks
- Only werks from the customer's major version on, for their edition and product: see
  "Werks" in SKILL.md.
- Without web access: cite only werks given to you with the request; otherwise no werk
  numbers (in a chat, give the werks.checkmk.com steps from SKILL.md if asked).
- With web access: find candidates on https://werks.checkmk.com (filters: Product, Edition,
  Major Version: the customer's and each later one) or with a search such as `site:checkmk.com/werk <error terms>`. Open
  https://checkmk.com/werk/<id> for each candidate before citing it: its "Versions" list
  gives the first version of each major version that has the fix, the editions, and "Not
  yet released" for a version that is not out yet.
- Cite only werks whose title and text explain this exact behavior. In the reply, give the
  number, title, the version that brings the fix (a later patch of the customer's major
  version, or a later major version) and the URL. Use security-class
  werks for CVE/advisory tickets.

## GitHub source code
Version-specific: always `release/<VERSION>`. Only `github.com/Checkmk/checkmk` is ever valid,
never a fork, mirror or third-party repo, however relevant it looks (see url_rules.md).
- Without web access: do not cite paths or line numbers; name the component in words.
- With web access: look the file up in `references/github_paths.json` under the customer's
  branch by check, agent or module name. If it is not there, search only within
  `site:github.com/Checkmk/checkmk`. Open the file on the customer's branch to confirm the path
  and read the current line number (they shift between patch levels). If the patch branch does
  not exist, use the minor branch (for example 2.4.0) and say so in the reply.
- Cite nothing when no specific source location helps the customer (most tickets).

## Videos
- Local: `videos[]` in sources_index.json. With web access: `site:checkmk.com/videos <topic>`.
- Cite only a page whose topic clearly matches (for example monitoring VMware). Most
  troubleshooting tickets need none.

## Blog posts
- Local: `blog[]` in sources_index.json. With web access: `site:checkmk.com/blog <topic>`.
- Cite only a directly relevant post.

## Integrations catalog
- For "monitor X" / "is there a check for X" tickets. Cite a slug only if it is in
  `integrations_slugs`, or, with web access, after opening the page and confirming it resolves.
  Never guess a slug from the technology name (for example /integrations/azure often does not
  exist). If unsure, link the integrations index.

## Checkmk Exchange plugins
- Only when the issue involves a non-bundled or community plugin, or an Exchange plugin could
  cover the customer's use case. Needs web access: search `site:exchange.checkmk.com <topic>`
  and open the plugin page to confirm it resolves.
- Cite nothing when a bundled check covers the need.
