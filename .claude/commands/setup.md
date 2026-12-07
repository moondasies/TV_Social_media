---
description: Re-run the tools & access check (A1) and report what works, with fixes.
---
Check and report as a table (works / broken / fix):
- Local: python3 + Pillow + numpy + matplotlib, ffmpeg, node ≥22, fonts in `assets/fonts/`. Render `tools/examples/*.json` with all three tools and look at the outputs.
- Remotion: `cd tools/remotion && npm i && npm run sync-assets && npx remotion still ChartReaction /tmp/x.png --frame=150 --browser-executable=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)`.
- Skills present in `.claude/skills/` (reinstall with the commands in `tools/README.md` if missing).
- Figma MCP: `whoami` (design@tradeved.com, "design's team").
- ElevenLabs: POST https://api.elevenlabs.io/v1/sound-generation (expect audio/mpeg, not 401).
- Network: curl/WebFetch each host in `config/sources.yaml` + api.pexels.com, pixabay.com, api.unsplash.com, query1.finance.yahoo.com, pinterest.com, instagram.com. List the blocked hosts for the founder to allow.
- Secrets present as env vars (names only, never print values).
