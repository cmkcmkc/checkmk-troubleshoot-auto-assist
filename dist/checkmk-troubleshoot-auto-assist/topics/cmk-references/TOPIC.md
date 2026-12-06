Topic cmk-references. Use when: Find and verify the references a reply cites as evidence or further reading: Checkmk KB articles, the latest Checkmk User Guide on docs.checkmk.com, werks, Checkmk source code on GitHub, videos, blog posts, the integrations catalog and Checkmk Exchange plugins. Use on every ticket that needs a link. Works with or without web access; never invent a URL.

# References: find, verify, cite

A reference does one of two jobs in the reply: it is evidence for a solution (a werk that
names the fix and its patch level, a docs section that defines the behavior), or it lets the
customer read further. Place each one next to the statement it supports, usually one to three
per reply. A missing link is better than a wrong one: never invent a URL, page ID, werk
number, slug or code path. URL rules are in references/url_rules.md, per-source detail in
references/sources.md.

## Local indexes (usable without web access)

These files ship with this skill (the Knowledge Base and the User Guide have no local list:
see "KB articles" and "Docs"):
- references/sources_index.json: videos, blog posts and integrations slugs, with
  url_templates.
- references/github_paths.json: Checkmk source file paths per branch.

## KB articles: only a checked link to a section that fits the problem

The Checkmk Knowledge Base (KB) is https://checkmk.atlassian.net/wiki/spaces/KB/overview. It
changes often, so there is no local list of its articles. A KB link is never written from
memory, from a page ID or from a heading: every KB URL is copied from where it was checked.

Cite a KB link only if it is highly relevant, which means one of these:
- It solves the customer's problem: the section describes the same symptom or error text
  as the customer's data, for the same component, and its fix fits their version and
  platform.
- It gives the steps for data the reply requests, for example the section on collecting
  agent output when the reply asks for the agent output. The command stays in the reply;
  the link gives the full steps.
Anything less (the same topic, a related component, a category page, the KB home page):
no KB link. At most two KB links per reply, each next to the statement it supports.

Where a KB link comes from:
- KB sections given with the request (an automation may add them with links it has
  checked): copy the URL exactly as given, anchor included. Never change or shorten it.
- With web access: search `site:checkmk.atlassian.net/wiki/spaces/KB <error text or
  topic>`, open the page and read it. Cite only a page that opened and showed the article,
  without a banner saying it is archived. Copy its URL from the page you opened. For a section, take the anchor only from the
  page's own table of contents (a link such as #Collecting-Agent-Output) and append it;
  if the page has no table of contents or the section is not in it, link the page and name
  the section in words ("section Collecting Agent Output").
- Without web access, and without sections given with the request: no KB link.
- A KB link the customer sent: refer to it ("the article you sent"); do not repeat it.

## Docs: a checked page or section of the latest User Guide that fits

The Checkmk User Guide is https://docs.checkmk.com/latest/en/. Link it on /latest/ whatever
the customer's version, in English: never a version path (/2.4.0/), never another language.
For a Checkmk Cloud (SaaS) customer it is https://docs.checkmk.com/saas/en/. A page given
from /master/en/ documents the version in development: say so in the reply. The User Guide
changes with every release, so there is no local list of its pages: a docs URL is copied
from where it was checked, never built from a title, a file name or memory.

Cite a docs link only if it is highly relevant, which means one of these:
- It answers what the customer asks: for "which ports must be open for Checkmk", the page
  https://docs.checkmk.com/latest/en/ports.html.
- It documents the feature or setting the reply relies on, and the customer's version has
  that feature (see cmk-version-lifecycle).
- It gives the steps for data the reply requests.
Anything less (the same topic, a general overview, the docs home page): no docs link.

Where a docs link comes from:
- Docs sections given with the request (an automation may add them with links it has
  checked): copy the URL exactly as given, anchor included. Never change or shorten it.
- With web access: search `site:docs.checkmk.com/latest/en <topic>`, open the page and read
  it. Cite only a page that opened and whose content fits. For a section, take the anchor
  only from the page's "On this page" table of contents (a link such as #registration);
  otherwise link the page and name the section in words.
- Without web access, and without sections given with the request: no docs link, except
  the ones these skills write out (the support diagnostics guide in the dump request, the
  version lifecycle overview in the lifecycle notice).
- A docs link the customer sent: refer to it; do not repeat it.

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
   Ultimate with Multi-Tenancy werks and Cloud werks only to that edition. The werk page
   lists the editions next to each version. Older names: Raw is Community, Enterprise is
   Pro, the self-hosted Cloud Edition (up to 2.3) is Ultimate, MSP is Ultimate with
   Multi-Tenancy.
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

1. Build the keywords: up to eight short phrases that name the problem by its meaning: the
   exact error text, the component or feature (for example "agent controller
   registration"), the technology (vSphere, Azure, LDAP), the symptom and the task (for
   example "ports to open in the firewall"). Where the customer's words differ from
   Checkmk's, use both. Add the kinds of data the reply will request (for example "agent
   output"). The same keywords serve every source: KB, docs, werks and the rest.
2. Look in the local indexes first: videos, blog, integrations catalog.
3. KB, docs and werks: see the sections above. Only if you can search or open web pages:
   look up GitHub file and line. Keep it to a few lookups per ticket.
4. Judge every candidate by its meaning, not by the words it shares with the request: keep
   it only if it is about the same problem of the same component, documents the feature
   the request asks about, or gives the steps for data the reply requests. Often none fits.
5. Verify (next section), then cite in the reply.

## Verification

Without web access:
- Cite videos, blog posts and integrations slugs only when they are in the local indexes.
  Cite KB and docs links only when they were given with the request (docs: or written out
  in these skills; see "Docs").
- Do not cite GitHub paths and line numbers, nor werk numbers other than werks given to you
  with the request. Describe the fix or the component in words instead.

With web access:
- Open a KB page before citing it, and take a section anchor only from its table of
  contents (see "KB articles").
- Open https://checkmk.com/werk/<id> before citing a werk, and check its versions (and
  whether they are released), editions and product (see "Werks").
- Open a docs page on /latest/en/ before citing it, and take a section anchor only from
  its table of contents (see "Docs").
- Open a GitHub file on release/<customer's full version> to confirm the path and read the
  current line number before citing it.
- A search result from checkmk.com/videos, checkmk.com/blog, checkmk.com/integrations or
  exchange.checkmk.com may be cited once its title matches the topic.

If verification fails, use the parent (the docs page without its anchor, the enclosing
source directory) or leave the reference out.

## What good looks like

- A werk is cited with its number, title, the version that brings the fix, and its URL, and
  only when it explains this exact behavior.
- A KB link is a checked URL of the section that solves the problem or gives the steps for
  requested data; most replies have none.
- A docs link is a checked page or section of the latest User Guide (saas for Checkmk
  Cloud) that answers the question, documents the feature the reply relies on, or gives
  the steps for requested data; its anchor comes only from the page's table of contents.
- Source code is cited only when it genuinely helps the customer understand the behavior: the
  full github.com/Checkmk/checkmk URL on release/<customer's version>, plus the same file's
  path on their own server.
- Video, blog, catalog and Exchange links appear only when their topic matches; most
  troubleshooting replies need none of them.
