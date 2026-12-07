# TradeVed brand book (content)

## Product facts (from tradeved.com, opened 7 Dec 2026). Only claim these
- **Ved AI**: "Get instant answers, simplify complex concepts, analyze markets, and learn faster with your AI-powered trading companion." (/ai)
- **Paper Trading**: "Practice in live market conditions using virtual money, test strategies, and build confidence before trading with real capital." (/paper-trading) ⚠️ See the live-data note in CLAUDE.md §5.
- **Journal**: "Track every trade, analyze your decisions, identify patterns, and improve discipline." (/journal)
- **Quiz**: interactive quizzes (/quiz). **Quest**: "bite-sized, gamified lessons" (/quest)
- **Calculator** (/calculators), **Glossary** (/glossary), **Leaderboard** ("Climb the ranks against traders across the country")
- **Assessment**, **Mentor**: coming soon. **Blog**: coming soon.
- Status: "Our Public Beta is almost here!" CTA: **Join waitlist** → https://www.tradeved.com/waitlist
- Taglines on site: "Learn first and then trade", "Bharat trade with knowledge", "Building the learning layer before trading"
- Site disclaimer: "Educational content only. It does not constitute investment advice, a recommendation, or a promise of returns."
- No prices, user numbers, ratings or testimonials exist. **Don't invent any.**

## Voice per page
| Page | Voice | Example line | Never |
|---|---|---|---|
| @tradeved.meme | Your funniest trader friend. Self-roast, Hinglish, short. The trader is the joke, never a group or a real person. | "Market band hua ya nahi? Technically… both." | Tips, mocking losses of specific people, slurs, politics |
| @tradewith.news | Calm, fast, friendly anchor. Facts first, then "what it means for you". | "Here's your week in one card." | Hype words ("explodes", "crashes" for a 1% move), predictions, calls |
| @tradewith.education | Patient senior. One concept, worked example, quiz. | "VWAP = each trade counts in proportion to its volume." | Recent prices on named securities, jargon without definitions |
| @tradewith.main | Confident, warm, practical. Belief + proof + CTA. | "Pehle practice, phir paisa." | Return promises, fake urgency, invented features |
| Blog | Clear teacher; SEO-structured; sourced. | | Thin content, AI filler, keyword stuffing |
| The Money Letter | One calm Sunday read. Friendly, a bit witty. | | Clickbait subject lines |

Positioning lines (from `research/competitors/baseline.md`):
- Meme: "Trading ka sach, hasi ke saath. Paper pe seekho, salary pe nahi."
- News: "Market ki khabar, tumhari bhasha mein, aur uska matlab tumhare paise ke liye."
- Education: "Seekho, practice karo, phir trade karo, Ved ke saath, step by step."
- Main: "Pehle practice, phir paisa."

## Visual identity
| Token | Value | Use |
|---|---|---|
| Background | `#000000` | all IG posts |
| Headline | Inter Black, white | 58–76 px on 1080 wide |
| Up / profit | `#26A65B` | keywords, buttons on news/main |
| Down / loss | `#EF5350` | keywords, down candles |
| Up candle | `#26A69A` | charts |
| Education accent | `#F5B700` | kickers, numbers, buttons on education |
| Chart panel / grid | `#131722` / `#1E2230` | charts |
| Card surface | `#111111`, line `#282828` | tiles, compare boxes |
| Source text | `#8A8A8A`, Inter Medium 19–20 px | footer right |
| Display alt | Anton (all-caps hooks on reels and covers) | optional |
Sizes: feed 1080×1350; reel/story 1080×1920; blog hero 1200×630.
Reel safe zone: keep faces and key text between y = 250 and y = 1500 (IG UI covers the top ~220 px and bottom ~380 px).
Photos: photoreal Indian everyday settings, one person, one emotion. AI-generated (Figma) or licensed stock. Never real or identifiable people.

## Pre-publish checklist (copy into each post.md review)
1. Hook readable in under 2 s on a phone at 30% size?
2. Every number traced to a source opened today (or flagged ⚠️ snippet-verified)? Calculations done in code?
3. Any buy/sell/hold, target, stop-loss, "tip", or return promise? → remove
4. Named security + price from the last 3 months on **education**? → remove or use an illustrative chart
5. Remix test: at least 3 of 5 changed; licence logged in `assets/LICENCES.md`
6. Any real person, celebrity, film still, logo or copyrighted audio? → remove
7. Mocks a group (religion, caste, gender, region)? → kill
8. 30-day repeat of topic or joke? → check `logs/content_log.csv`
9. Correct handle, footer, disclaimer (news/education), alt text, CTA or question
10. Looked at the final file (and 3 reel frames) yourself
