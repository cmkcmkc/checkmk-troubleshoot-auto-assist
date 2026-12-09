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
For Checkmk support only, never in the reply, and only when no werk explains the problem and
the customer's major version is in active maintenance today: see "Source code" in SKILL.md.
Only `github.com/Checkmk/checkmk` is ever valid (see url_rules.md).
- Without web access: no code.
- With web access: take the newest patch tag of the customer's major version, go down the
  tree at that tag by what the folder and file names mean (a traceback names the file and
  the function), open the file at the tag and take the line number from it.
- Most tickets need none.

## Videos
- Local: `videos[]` in sources_index.json. With web access: `site:checkmk.com/videos <topic>`.
- Cite only a page whose topic clearly matches (for example monitoring VMware). Most
  troubleshooting tickets need none.

## Blog posts
- Local: `blog[]` in sources_index.json. With web access: `site:checkmk.com/blog <topic>`.
- Cite only a directly relevant post.

## Check plug-ins catalog (checkmk.com/integrations)
Live only, no local list: see "Check plug-ins catalog" in SKILL.md.
- Given with the request: copy the URL exactly as given.
- With web access: open the index https://checkmk.com/integrations. It lists every page by
  category (for example "Operating Systems > Microsoft Windows") and title, each linked to
  its page. Find the plug-in by its title, category or name, open the page and read it: its
  heading is "Check manual page of <name>", then the title, "Included in" (editions),
  "Supported Agents" (data source), what the plug-in does, its item and its discovery.
- Cite it only if the page opened as the manual page of the plug-in you name; a name that
  does not exist shows "Page Not Found". Never guess a name from the technology (for
  example /integrations/azure does not exist).
- Never the pages "local" (local checks) or "mrpe" (MRPE): the User Guide documents them, so
  link the User Guide instead.
- Without web access, and without pages given with the request: name the plug-in in words
  and give no catalog link.

## Checkmk Exchange plugins
- Only when the issue involves a non-bundled or community plugin, or an Exchange plugin could
  cover the customer's use case. Needs web access: search `site:exchange.checkmk.com <topic>`
  and open the plugin page to confirm it resolves.
- Cite nothing when a bundled check covers the need.
