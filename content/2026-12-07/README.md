# Sample day: Mon 7 Dec 2026 (for founder review)

Nothing has been published (`auto_publish: false`). Each post folder has `post.md` (caption, hashtags, alt text, first comment, time, sources, licence, remix notes) and `spec.json` (re-render with `tools/`).

## ⚠️ Read first: verification status
The cloud sandbox's network allowlist blocks every news and official host: NSE, BSE, RBI, SEBI, PIB, Business Standard, Kotak Neo, Moneycontrol, etc. Research ran on **web-search result text** (44 searches for the radar, 78 for the competitor baseline). Each fact matches across 2–4 outlets, but **no source page was opened**, which breaks the §5 rule. Every post is marked "⚠️ snippet-verified".
**Decision:** allow the hosts (see the top-level report) or spot-check the sources in each `post.md` yourself before posting.

## Anchor
**NSE's new 3:30–3:40 closing auction, live from today.** It's brand new, every trader is confused by it, no approved sample used it, and an education platform owns this explainer naturally. Second theme: the RBI-hike aftermath (loans reprice faster than FDs; bank stocks rose). Full plan: `research/daily/2026-12-07/plan.md`; radar with 14 scored ideas: `radar.md`.

## What was made
| Time | Channel | Post | Folder |
|---|---|---|---|
| 08:45 | news | Week Ahead card (Fri closes + this week's events) | `news/01_morning_week_ahead/` |
| 13:00 | meme | "Loan rate hike: live in 24 hours / FD rate hike: still in transit" | `meme/01_loan_vs_fd/` |
| 18:00 | news | 5-slide carousel "RBI hiked. Bank stocks went up. Why?" | `news/02_evening_banks_up/` |
| 18:30 | main | Paper Trading feature card "New market rules? Practise before you play." | `main/01_paper_trading_new_rules/` |
| 19:30 | education | 6-slide carousel on the closing auction | `education/01_closing_auction/` |
| 21:00 | meme | 8 s reel "NSE's new closing auction, day 1" (chart → boom → confused-at-the-clock reveal) | `meme/02_reel_closing_auction/` |
| n/a | blog | "Paper Trading in India: How to Start and the Mistakes That Make It Useless" (~1,780 words, FAQ + Article JSON-LD, hero image) | `blog/` |
| n/a | repurpose | 1 Telegram, 2 X, 1 LinkedIn | `repurpose/kit.md` |

New reaction photos (Figma AI, 3 credits): `bored_fd_waiting_woman`, `confused_clock_guy`, `focused_student_notebook`. One reused photo: `confused_office_phone` on the news carousel (same face as approved sample 02).
I looked at every image and at 4 frames of the reel.

## Decisions needed
1. **Network allowlist** (above). Without it the "source opened" rule can't be met.
2. **Handles:** `@tradewith.news`, `@tradewith.education`, `@tradewith.main` are placeholders in `config/channels.yaml`. Should main reuse the existing `@tradeved_official`?
3. **"Live market data" claim (main card + blog):** the blog agent found SEBI's Nov 2024 advisory and May 2024 circular restricting paper trading on real-time prices. Please confirm TradeVed's data arrangement, or I'll change the wording to "market-like conditions".
4. **SEBI education price-lag rule:** press reports a 30-day lag from 1 Jul 2026 (vs 3 months under the Jan 2025 rule). I'm applying 3 months until you confirm.
5. **Blog home:** tradeved.com/blog is "coming soon". Where should articles go?
6. **ElevenLabs:** the connected key returns "Invalid API key". Reels currently use our own synthesised SFX, which works fine.
7. **Remotion licence:** free for companies with ≤3 people; larger companies need a paid licence.
8. **Posting times:** 08:45 has already passed today; this day is a template.

## Not done today (and why)
- Real-data charts: Yahoo Finance is blocked, so every chart is labelled "Illustrative chart" with no prices.
- Pinterest/Instagram trend browsing: blocked. Formats came from search results only.
- /gtm (Monday): not part of PART A; it starts after approval.
