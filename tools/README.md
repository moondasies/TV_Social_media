# tools/

| Script | Makes | Example |
|---|---|---|
| `tvlib.py` | shared palette, fonts, `{g|markup}` rich text, photo crop, candlestick panel, footer | n/a |
| `make_meme.py` | static meme 1080×1350 (`layout`: photo / chart_photo / duo) | `examples/meme_photo.json`, `examples/meme_chart_photo.json` |
| `make_reel.py` | chart + reaction reel 1080×1920, 30 fps, H.264 CRF 23 + AAC, SFX auto-mixed | `examples/reel_chart_reaction.json` |
| `make_card.py` | `news_morning`, `carousel` (cover/points/stat/chart/compare/cta), `feature`, `blog_featured` | `examples/*.json` |
| `sfx.py` | synthesised tick/whoosh/boom/riser/pop → `assets/sfx/` | `python3 tools/sfx.py` |
| `remotion/` | the same reel as a Remotion composition (same JSON spec) | see `remotion/README.md` |
| `templates/` | blog article + newsletter skeletons | n/a |

Run from the repo root: `python3 tools/make_meme.py content/<date>/meme/<post>/spec.json`. Output paths in specs are relative to the repo root.
Requirements: Python 3.11+, Pillow, numpy (`pip install pillow numpy matplotlib fonttools`), ffmpeg, Node 22 (Remotion only).

## Skills (project scope, `.claude/skills/`)
Installed 7 Dec 2026 with:
```
npx -y skills add remotion-dev/skills --skill '*' -a claude-code -y
npx -y skills add elevenlabs/skills --skill sound-effects -a claude-code -y
npx -y skills add digitalsamba/agent-video-toolkit --skill ffmpeg -a claude-code -y
npx -y skills add coreyhaines31/marketingskills --skill social --skill copywriting --skill copy-editing --skill content-strategy --skill seo-audit --skill ai-seo --skill schema --skill competitor-profiling --skill competitors --skill reverse-engineer-marketing --skill customer-research --skill emails --skill lead-magnets --skill community-marketing --skill influencer-marketing --skill video --skill image --skill launch --skill marketing-ideas --skill marketing-psychology --skill analytics -a claude-code -y
npx -y skills add anthropics/skills --skill skill-creator --skill frontend-design -a claude-code -y
```
