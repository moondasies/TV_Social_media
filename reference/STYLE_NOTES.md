# STYLE NOTES: the quality bar

Written 7 Dec 2026 after opening every approved sample at full size and pulling reel frames at 0.3, 1, 2, 3, 4.5, 6 and 7.5 s (`frames/reel_1s.jpg`, `reel_3s.jpg`, `reel_6s.jpg`).
All colours below were sampled from the actual files. They are not guesses.

## Canvas and grid

| | Static meme | Reel |
|---|---|---|
| Size | 1080×1350 (4:5) | 1080×1920 (9:16), 30 fps, H.264 + AAC, 8 s |
| Background | pure black `#000000` | pure black `#000000` |
| Side margin for panels | 36 px | 32 px |
| Footer band | bottom ~90 px, black | bottom ~60 px, black |

Layout is stacked bands with no overlap: **headline band → (chart panel) → photo → footer**. Text never sits on top of the photo. That keeps it readable at thumbnail size.

## Typography

- **Headline:** Inter Black (900), white `#FFFFFF`, centred, tight leading (~1.15). Size is about 58–62 px on 1080 wide, 2–3 lines and 35 characters per line at most.
- **Keyword colouring:** only the "data" word(s) change colour. Green `#26A65B` for up, profit or the expectation ("25 bps", "+1,500 pts off the low"). Red `#EF5350` for down, loss or the shock ("50 bps", "75 bps", "3-day fall"). Use one or two coloured spans per headline, never whole lines.
- **Setup line (optional):** Inter Bold/ExtraBold, light grey `#D0D0D0`, about 40 px, under the headline. Use it for the "Me who…" punchline set-up or a parenthetical "(the home loan EMI is next)".
- **Reel bottom label:** Inter Black, green or red, about 46 px, directly above the reaction photo ("Gift Nifty on Monday morning:").
- **Watermark:** `@tradeved.meme`, Inter Bold, white, about 26 px, bottom-left.
- **Source line:** Inter Medium/Regular, grey `#8A8A8A`, about 19 px, bottom-right. It holds the hard fact plus date ("Repo 5.50% → 6.00% · RBI policy, 4 Dec 2026"). This is how we stay factual without cluttering the joke.
- Anton is available for all-caps, condensed hooks on reels and covers. The samples use Inter only.

## Chart panel

- Fill `#131722`, faint grid `#1E2230`, no border radius (or ≤8 px).
- Title top-left: ticker plus timeframe ("BANKNIFTY · 15m", "NIFTY 50 · 30m"), Inter Bold, `#D1D4DC`, ~26 px. Under it, **"Illustrative chart"** in grey ~16 px whenever the candles aren't real OHLC data.
- Candles: up teal `#26A69A`, down red `#EF5350`. Thin wicks, about 8–10 px bodies, 60–80 candles across the panel.
- X-axis day labels (Tue / Wed / Thu / Fri / Mon) in grey ~14 px along the bottom. There's no y-axis price scale on illustrative charts, so we never print unsupported prices.
- An in-chart annotation is allowed (green "GIFT NIFTY: GAP-UP" next to the gap).
- The chart's shape *is* the story: slow bleed, V-recovery, gap-up.

## Photo

- Photoreal, warm, natural Indian domestic or office settings: a PG/hostel room, a corporate corridor, a middle-class living room with a steel tumbler and calculator.
- One person and one clear emotion: shock (hands on head), side-eye confusion (phone in hand), defeated dad (hand on cheek, banyan vest), celebrating friend (fists up).
- The face sits in the upper-middle of the crop and is never covered by text.
- Each photo is cropped full-bleed across the width.

## Joke structure (what makes them work)

1. **Expectation vs reality with real numbers:** "Street: RBI will hike **25 bps** / RBI on Friday: **50 bps**". The colour contrast carries the punch before you read it.
2. **Event → market → "Me holding X":** "RBI: hikes 50 bps / Bank Nifty: +1,500 pts off the low / Me holding puts:". The reaction photo is the punchline.
3. **Family / real-life consequence:** "Papa after finding out the repo rate is up **75 bps** in just two months". Markets reach the dinner table. Very shareable to family WhatsApp.
4. **POV + chart story + reveal (reel):** "POV: you didn't panic-sell during Nifty's **3-day fall**". The chart bleeds, gaps up, then the celebrating photo punches in.

Every joke names a real event (RBI, Nifty, Bank Nifty, Gift Nifty), and the footer carries the fact and date. None of them gives advice.

## Reel pacing (04_reel_gift_nifty_gapup.mp4, 8.0 s)

| t | What's on screen |
|---|---|
| 0.0 s | Headline already on screen (hook in frame 1), empty chart panel, footer |
| 0–3.5 s | Candles draw left→right at a steady pace with a tick SFX per candle. Green start, long red bleed through Tue–Fri |
| ~3.5 s | Small Friday recovery, then a **gap** and green Monday candles. "GIFT NIFTY: GAP-UP" label appears. Whoosh |
| ~4 s | Green label "Gift Nifty on Monday morning:" plus the celebrating photo punch-in (scale pop) on a **boom** |
| 4–8 s | Hold for reading and loop. Trending audio gets added in-app |

**Weak spots to improve (from the frames):**
- From 0 to 4 s the lower ~45% of the frame (y ≈ 1110–1550) is empty black. Next version: place the chart lower or larger, or show a subtle "wait for it…" teaser so the frame never looks unfinished.
- The headline is about 62 px, which is a little small for a 9:16 phone feed. Go to 68–76 px, or Anton for the first 2–3 words.
- Hold 3–4 s after the punch for the loop; 8 s total is right for this joke. Don't go over 15 s.

## Do / don't checklist

- ✅ Black bg, white Inter Black, one or two green/red keywords, footer with watermark plus source and date.
- ✅ Real event named; fact in the source line; "Illustrative chart" whenever candles aren't real data.
- ❌ Text over faces, more than 3 headline lines, emojis in the image, cartoon people (education only), any logo except ours, exact prices on illustrative charts.
