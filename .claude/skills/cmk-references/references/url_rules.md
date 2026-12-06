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

## GitHub source code
- Give a FULL URL, never a bare repo-relative path. A path on its own is not a reference: it
  cannot be clicked and hides which version it came from.
  Don't: "cmk/plugins/aws/constants.py - AWS constants including instance type definitions"
  Do:    "https://github.com/Checkmk/checkmk/blob/release/2.4.0p30/cmk/plugins/aws/constants.py
          - AWS constants including instance type definitions"
- Pair every cited file with its ON-SITE path, so the customer can read it on their own server
  without GitHub. Map `cmk/<rest>` → `$OMD_ROOT/lib/python3/cmk/<rest>`. Give both, GitHub first.
  Do: https://github.com/Checkmk/checkmk/blob/release/2.4.0p30/cmk/special_agents/agent_aws.py
      $OMD_ROOT/lib/python3/cmk/special_agents/agent_aws.py
- Branch is always `release/<VERSION>` with the customer's FULL version string (e.g. 2.4.0p30),
  never master, never another version's branch, never the bare repo URL.
  Browse: https://github.com/Checkmk/checkmk/tree/release/<VERSION>
  File:   https://github.com/Checkmk/checkmk/blob/release/<VERSION>/<path>#L<line>
- The branch is reliable; the PATH is NOT reliable from memory. The tree is reorganized between
  versions, so a path you are confident about may only have existed in an older one. Cite a
  path only after opening the file on the customer's branch, and take the line number from
  that file.
  Don't: cite cmk/utils/aws_constants.py for a 2.4.0p30 customer; it exists on no 2.4 branch,
  where those constants live at cmk/plugins/aws/constants.py.
- Only https://github.com/Checkmk/checkmk is ever valid: never a fork, mirror, community or
  personal repository, or gist, however on-topic it looks. Search only within
  `site:github.com/Checkmk/checkmk`; an unscoped search is how a third-party lookalike gets
  cited instead of the real repo.
- If you cannot verify an exact path and line, link the verified enclosing file or directory on
  the correct branch, or leave the link out and name the component in the reply. If the exact
  patch branch does not exist, use the minor-version branch and say so. A link that does not
  resolve is worse than no link.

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
- https://checkmk.com/integrations/<slug> . Never guess the slug: use one listed in
  sources_index.json, or confirm it resolves. If unsure, link the integrations index or leave
  it out.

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
- Every other field: full URLs. KB URLs only in the KB field, werks only in the werk field, and
  so on. Use [] when empty; never omit a field.
