# Playbook: @tradewith.news (daily habit)
**Cadence:** 08:45 morning card + 18:00 evening explainer (carousel or reel). **Positioning:** "Market ki khabar, tumhari bhasha mein, aur uska matlab tumhare paise ke liye."

## Formats
- **Morning card** (`make_card.py type news_morning`): kicker, headline, 4 stat tiles (previous close / Gift Nifty / repo / FII), "What to watch today". Mondays: **Week Ahead** variant.
- **Evening explainer carousel** (`type carousel`, 4–6 slides): cover (photo + question) → stat → points → compare → CTA.
- **Evening reel** (occasionally): the chart-reaction template with real data. Label "Illustrative" if the data isn't real.

## Recurring series
- **Market Ka Matlab**: daily close: index move, one "why", one "what it means for you".
- **Kal Ka Calendar**: tomorrow's events (expiry, data, IPO windows, holidays).
- **Number of the Day**: one striking sourced stat.

## Rules
- Facts only, each with source + time. Official sources first. No predictions, no "should you buy".
- Single stocks only as news facts (results, orders), never as picks. Grey-market numbers only if quoted by a news outlet and labelled unofficial.
- Every caption ends: "For information/education only. Not investment advice."
- If a number can't be confirmed on an opened page, flag it ⚠️ or drop it.

## Before you call it done
Run the checklist in `config/brand.md`, the remix test (CLAUDE.md §4), and the definition of done (CLAUDE.md §8). Log every post in `logs/content_log.csv`.
