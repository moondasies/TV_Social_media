---
description: Daily content run (radar → plan → make → package → check → log → README). Run ~07:30 IST.
---
Today is $ARGUMENTS (default: today's date in IST). Follow CLAUDE.md. Never publish (auto_publish: false).

1. **Radar** → `research/daily/<date>/radar.md`. 25+ searches; open every source you cite (WebFetch). If a host is blocked, mark the fact "⚠️ snippet-verified". Cover: pre-open (Gift Nifty, global cues), yesterday's close, big movers, results, IPOs, RBI/SEBI/govt, FII/DII, expiry and events, competitors' and meme pages' last 24 h (`research/competitors/baseline.md`), trending formats/audio, cricket/OTT/festivals/salary week, audience questions. Use subagents in parallel for radar + blog research when useful.
2. **Score** each idea /100 (shareability 25, timeliness 20, relatability 20, hook 15, originality 10, TradeVed fit 10). Pick 1 anchor + per-channel ideas → `research/daily/<date>/plan.md`. Check `logs/content_log.csv`: no topic or joke repeated within 30 days.
3. **Make** (specs next to outputs in `content/<date>/<channel>/<nn_slug>/`):
   - meme ×2 (≥1 reel) · news ×2 (08:45 card, 18:00 explainer) · education ×1 · main ×1
   - Tools: `tools/make_meme.py`, `tools/make_reel.py`, `tools/make_card.py`. New reaction photos: Figma `generate_image` (paid, so reuse where sensible; save to `assets/photos/`, log in `assets/LICENCES.md`).
   - Compute every number with Python.
4. **Look** at every image and 3 frames of every reel (ffmpeg) yourself. Fix anything below `reference/` quality.
5. **Package** `post.md` per post: hook, on-screen text, caption, 8–12 hashtags, alt text, first comment, posting time (meme 13:00 & 21:00; news 08:45 & 18:00; education 19:30; main 18:30), story/poll idea, sources, asset licence, inspiration + remix changes.
6. **Repurpose kit** → `content/<date>/repurpose/`: 1 Telegram, 2 X, 1 LinkedIn from the best asset.
7. **Blogs Mon/Wed/Fri** → `content/<date>/blog/` per `channels/blog/PLAYBOOK.md`.
8. **Check + log**: brand checklist, remix test, append rows to `logs/content_log.csv`.
9. **Summary** → `content/<date>/README.md`: what was made, why, ⚠️ verification status, decisions needed.
10. Commit and push on the session branch.
