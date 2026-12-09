# URL construction & verify-before-cite

## Documentation (docs.checkmk.com)
- Always /latest/en/, whatever the customer's version, e.g.
  https://docs.checkmk.com/latest/en/ports.html. Checkmk Cloud (SaaS) customers: /saas/en/.
  Never a version path (/2.4.0/), never another language (/de/).
- A docs URL is copied, never built: from the sections given with the request, or from the
  page you opened (see "Docs" in SKILL.md). Never from memory, a file name or a title.
- Link a section only with an anchor from the page's "On this page" table of contents, e.g.
  https://docs.checkmk.com/latest/en/agent_linux.html#registration. No anchor you could
  copy: link the page and name the section in words.
- Never a search link (?lquery=...) or the docs home page.

## GitHub source code (for Checkmk support only)
- Never in the reply to the customer: no link, no quote, no path. Only in your answer to a
  Checkmk support engineer, or in a note or field the customer does not see, and only under
  the conditions of "Source code" in SKILL.md.
- Only https://github.com/Checkmk/checkmk is ever valid: never a fork, mirror, community or
  personal repository, or gist, however on-topic it looks.
- Always a tag: the newest patch release of the customer's major version, for example
  v2.4.0p42 (how to find it: "Source code" in SKILL.md). Never a branch, never master, never
  release/<version>, and not the customer's own patch release unless it is the newest.
  Browse: https://github.com/Checkmk/checkmk/tree/<tag>
  File:   https://github.com/Checkmk/checkmk/blob/<tag>/<path>#L<line>
- Give a FULL URL, never a bare repo-relative path: a path on its own cannot be clicked and
  hides which version it came from.
- The PATH is NOT reliable from memory. The tree is reorganized between versions, so a path
  you are confident about may only have existed in an older one. Give a path only after
  opening the file at the tag, and take the line number from that file.
  Don't: cmk/utils/aws_constants.py for 2.4; it does not exist at v2.4.0p42, where those
  constants live at cmk/plugins/aws/constants.py.
- If you cannot open the file at the tag and read the line there, give no code link. A link
  that does not resolve is worse than no link.

## Werks
- Canonical source: https://checkmk.com/werks . Link a specific werk as
  https://checkmk.com/werk/12345 .
- In the reply: "Werk #12345 (<title>) fixes this in <version>: https://checkmk.com/werk/12345".
  <version> is a later patch release of the customer's major version, or, if their major
  version has no fix, the first later major version that has it (see "Werks" in SKILL.md).
- Verify before citing: open https://checkmk.com/werk/<id> and confirm it resolves. Never
  cite a werk number from memory. Without web access, cite only werks given to you with the
  request, otherwise no werk numbers.
- Do not use the GitHub .werks directory.

## Integrations catalog
- https://checkmk.com/integrations/<name> , the "Check manual page of <name>". Copied from
  where it was checked: given with the request, or the page you opened that shows the manual
  page of that plug-in. Never built from a plug-in's name or from memory. If unsure, leave
  it out.
- Only for a check plug-in the reply recommends or whose service shows the problem. Never
  /integrations/local or /integrations/mrpe: for local checks and MRPE, link the User Guide.

## KB (checkmk.atlassian.net/wiki/spaces/KB)
- A KB URL is copied, never built: from the sections given with the request, or from the
  page you opened (see "KB articles" in SKILL.md). Never from memory, a page ID or a title.
- Form: https://checkmk.atlassian.net/wiki/spaces/KB/pages/<id>/<title>#<anchor>, the anchor
  only as the page's table of contents shows it, e.g.
  https://checkmk.atlassian.net/wiki/spaces/KB/pages/9473296/How+to+collect+troubleshooting+data+for+various+issue+types#Collecting-Agent-Output
- No anchor you could not copy: link the page and name the section in words.

## If your workflow also asks for separate reference fields
Some workflows ask for reference lists next to the reply (for example related_kb_articles,
related_werks, related_code, related_video, related_blog, related_plugins_catalog,
related_plugins_exchange). Fill them with the same verified items you cite:
- related_werks: bare digits only, e.g. ["12345"]. No "Werk #", no URL, no patch level. A
  renderer builds the link from the digits, so anything else corrupts it.
- related_code: only if the field is for Checkmk support and never shown to the customer,
  and only under the conditions of "Source code" in SKILL.md; otherwise [].
- Every other field: full URLs. KB URLs only in the KB field, werks only in the werk field, and
  so on. Use [] when empty; never omit a field.
