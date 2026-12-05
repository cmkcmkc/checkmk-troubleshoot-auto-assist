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
- references/werks_index.jsonl: every werk with the patch level that fixed it per branch.
  It is about 7 MB, so many tools cannot load it. Use it only if you can search files.

## Workflow

1. Build the search terms: the exact error string, the component or feature (for example
   "agent controller registration"), the technology (vSphere, Azure, LDAP) and the
   customer's version.
2. Look in the local indexes first: KB, docs, videos, blog, integrations catalog.
3. Only if you can search or open web pages: look up werks, GitHub file and line, and docs
   pages the index does not list. Keep it to a few lookups per ticket.
4. Verify (next section), then cite in the reply.

## Verification

Without web access:
- Cite KB articles, docs pages, videos, blog posts and integrations slugs only when they are
  in the local indexes.
- Do not cite werk numbers or GitHub paths and line numbers. Describe the fix or the
  component in words instead.

With web access:
- Open https://checkmk.com/werk/<id> before citing a werk, including IDs from the local index.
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
