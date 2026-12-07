# Remotion reel template (ChartReaction)
The same JSON spec as `tools/make_reel.py` (headline, chart.segments, teaser, reveal, source, duration).
```
cd tools/remotion
npm install
npm run sync-assets          # copies photos, SFX and fonts into public/ (git-ignored)
B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
npx remotion render ChartReaction out.mp4 --props=../examples/reel_chart_reaction.json --browser-executable="$B"
```
- `--browser-executable` is needed only because remotion.media (Remotion's own browser download) is blocked in the cloud sandbox. Drop it where that host is reachable.
- Licence: Remotion is free for individuals and companies with ≤3 employees. Larger companies need a company licence (remotion.pro). Founder to confirm.
- Use Remotion for richer motion (springs, text animation, captions). Use `make_reel.py` for speed (about 3 s per reel).
