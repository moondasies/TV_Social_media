# Playbook: Blog (Google + AI search)
**Cadence:** Mon/Wed/Fri (inside /daily). 1,200–2,000 words; pillar pages 2,500–3,500. Template: `tools/templates/blog_article.md`.
**Positioning:** "The beginner's trading library that makes you practise every lesson."

## Process
1. Keyword research: autocomplete variants, People-Also-Ask, top-5 ranking pages and their gaps → `research.md`.
2. Outline to beat the gaps; a "Quick answer" box for AI search; table; numbered steps; mistakes; TradeVed section; 6 FAQs; sources.
3. FAQPage + Article JSON-LD (note: FAQ rich results are limited on Google, but the schema still helps AI parsers).
4. Featured image 1200×630 (`make_card.py type blog_featured`).
5. Skills: seo-audit, ai-seo, schema, copywriting, copy-editing.
Output: `content/<date>/blog/{article.md, meta.json, research.md, featured.jpg}`.

## Clusters
Trading basics · candlesticks and charts · risk management · F&O explained (cite SEBI loss studies) · trading psychology · paper trading · market events explained · money basics · scams and safety.

## Series
- **Beginner Ka Blueprint** (pillars) · **Myth vs Data** · **Paper Trade Lab** (case studies on lagged data)

## Rules
"For education only. Not investment advice." at the end. No named-security recent prices. Every stat linked. Internal links: /paper-trading, /journal, /ai, /quiz, /quest, /glossary, /calculators, /waitlist.
Note: tradeved.com/blog is "coming soon". Articles queue here until the founder publishes.

## Before you call it done
Run the checklist in `config/brand.md`, the remix test (CLAUDE.md §4), and the definition of done (CLAUDE.md §8). Log every post in `logs/content_log.csv`.
