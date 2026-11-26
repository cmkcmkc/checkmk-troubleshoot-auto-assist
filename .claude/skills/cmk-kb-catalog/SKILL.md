---
name: cmk-kb-catalog
description: >-
  The authoritative list of Checkmk KB article and category URLs, plus the rule that KB
  URLs must come ONLY from this list (never invented, never referenced by ticket number).
  Use whenever populating related_kb_articles or citing a KB article in the reply.
---

# KB article catalog

Base: https://checkmk.atlassian.net/wiki/spaces/KB/pages

Rules:
- Reference ONLY URLs listed here. Never invent or guess a KB URL or page ID.
- Never reference a KB article by ticket number (e.g. "KB article SUP-12345").
- Prefer a KB article over docs.checkmk.com when one matches; include both when relevant
  (KB first, then docs). If none match, say "No matching KB article found" and use docs.
- Ordering in related_kb_articles: specific KB article, then KB category page, then docs URL.
- Always output the full URL, never a bare page ID.
- Blog/video/Exchange/catalog URLs do NOT go in related_kb_articles.

See references/kb_index.md for the full list of category pages and troubleshooting articles.
