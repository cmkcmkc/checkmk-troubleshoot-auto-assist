Topic cmk-references. Use when: Find and verify the references a reply cites as evidence or further reading: Checkmk KB articles, docs.checkmk.com pages for the customer's version, werks, Checkmk source code on GitHub, videos, blog posts, the integrations catalog and Checkmk Exchange plugins. Use on every ticket that needs a link. Works with or without web access; never invent a URL.

# References: find, verify, cite

A reference does one of two jobs in the reply: it is evidence for a solution (a werk that
names the fix and its patch level, a docs section that defines the behavior), or it lets the
customer read further. Place each one next to the statement it supports, usually one to three
per reply. A missing link is better than a wrong one: never invent a URL, page ID, werk
number, slug or code path. URL rules are in references/url_rules.md, per-source detail in
references/sources.md.

## Local indexes (usable without web access)

These files ship with this skill:
- references/kb_index.json: the KB allowlist. URL = url_template + page_id.
- references/kb_index.md: the same KB list as readable links.
- references/sources_index.json: docs slugs, videos, blog posts and integrations slugs, with
  url_templates. Build docs URLs with the customer's version.
- references/github_paths.json: Checkmk source file paths per branch.

## Werks: from the customer's major version on, for their edition and product

The version is required; the edition and the product narrow the choice when they are
known. Check them in this order:
1. Version: read werks from the customer's major version and later ones. The werk page
   lists under "Versions" the first version of each major version that has it (for example
   2.4.0p44, 2.5.0p22 and 3.0.0b1). Compare them with the customer's version (2.4.0p30):
   - In the customer's major version, at or below their patch level: the customer already
     has it. It cannot be the fix for a problem they still have, but it may explain a
     changed behavior.
   - In the customer's major version, above their patch level: the update to that patch
     release (2.4.0p44) brings the fix.
   - Only in later major versions: the customer's major version does not get the fix; the
     lowest of those versions brings it (2.5.0p22, or 2.5.0 for a werk first in 2.5.0b1).
     Name the major-version update and its effort (see cmk-version-lifecycle and
     cmk-updates).
   - Only in major versions older than the customer's: it does not apply; never cite it.
   A version the page marks "Not yet released" cannot be installed yet: say that the fix
   comes with it, and name the first released version with the fix, if there is one.
   Without the patch level, say which patch release brings the fix and ask for the
   customer's full version (2.4.0p30, not 2.4).
2. Edition, if known: the werk's edition must be the customer's or one the customer's
   edition includes; if not known, say which editions a cited werk is for. Community werks
   apply to every edition; Pro werks to Pro, Ultimate, Ultimate with Multi-Tenancy and
   Cloud (SaaS); Ultimate werks to Ultimate, Ultimate with Multi-Tenancy and Cloud;
   Ultimate with Multi-Tenancy werks and Cloud werks only to that edition. The werk page lists the editions next to each version. Older names: Raw is
   Community, Enterprise is Pro, the self-hosted Cloud Edition (up to 2.3) is Ultimate, MSP
   is Ultimate with Multi-Tenancy.
3. Product, if known: Checkmk (the software), Appliance or Cloud (SaaS Platform).
   Appliance werks carry firmware versions (1.7.28): compare them with the appliance's
   firmware version the same way. An appliance runs Checkmk, so Checkmk werks for its
   Checkmk version apply to it as well. If not known, use Checkmk werks.

If the version is not known: in a chat, ask for it before citing a werk (INTAKE.md);
otherwise cite none. A missing edition or product does not hold a werk back.

Where werks come from:
- Werks given with the request (an automation may add a list already filtered by version,
  edition and product, with a note on each about the customer's version): use only those,
  and check their text against the problem.
- With web access: https://werks.checkmk.com filters by Product, Edition and Major Version;
  select the customer's major version and each later one. Or search
  `site:checkmk.com/werk <error terms>`. Open https://checkmk.com/werk/<id> and check the
  three points above before citing it.
- Without web access and without a given list: cite no werk numbers, and troubleshoot from
  the data as usual. In a chat, if the person asks whether a fix exists, say once that you
  cannot look up werks here, and give them the steps: open https://werks.checkmk.com, set
  Product, Edition and Major Version (theirs and each later one), and search for the error
  text or the component; or turn on web search in the chat app and ask again.
Cite only werks whose title and text explain this exact behavior.

## Workflow

1. Build the search terms: the exact error string, the component or feature (for example
   "agent controller registration"), the technology (vSphere, Azure, LDAP) and the
   customer's version.
2. Look in the local indexes first: KB, docs, videos, blog, integrations catalog.
3. Werks: see "Werks" above. Only if you can search or open web pages: look up GitHub file
   and line, and docs pages the index does not list. Keep it to a few lookups per ticket.
4. Verify (next section), then cite in the reply.

## Verification

Without web access:
- Cite KB articles, docs pages, videos, blog posts and integrations slugs only when they are
  in the local indexes.
- Do not cite GitHub paths and line numbers, nor werk numbers other than werks given to you
  with the request. Describe the fix or the component in words instead.

With web access:
- Open https://checkmk.com/werk/<id> before citing a werk, and check its versions (and
  whether they are released), editions and product (see "Werks").
- Open a GitHub file on release/<customer's full version> to confirm the path and read the
  current line number before citing it.
- Open a docs URL after converting it to the customer's version path, to confirm it exists.
- A search result from docs.checkmk.com, checkmk.com/videos, checkmk.com/blog,
  checkmk.com/integrations or exchange.checkmk.com may be cited once its title matches the
  topic.

If verification fails, use the parent (the docs page root, the enclosing source directory)
or leave the reference out.

## What good looks like

- A werk is cited with its number, title, the patch level that fixes it for the customer's
  branch, and its URL, and only when it explains this exact behavior.
- Docs links point to the customer's version path and to the section anchor when one exists.
- Source code is cited only when it genuinely helps the customer understand the behavior: the
  full github.com/Checkmk/checkmk URL on release/<customer's version>, plus the same file's
  path on their own server.
- Video, blog, catalog and Exchange links appear only when their topic matches; most
  troubleshooting replies need none of them.
