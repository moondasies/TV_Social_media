#!/usr/bin/env python3
"""Static meme (1080×1350) from a JSON spec.

Usage: python3 tools/make_meme.py spec.json [more.json ...]

Spec keys:
  out        output path (.jpg recommended)
  headline   markup text, e.g. "Street: RBI will hike {g|25 bps}\nRBI on Friday: {r|50 bps}"
  setup      optional grey line under the headline ("Me who took a floating-rate home loan:")
  layout     "photo" (default) | "chart_photo" | "duo"
  photo      file in assets/photos/ (or absolute path); focus [fx, fy] 0..1
  chart      {title, segments, seed, day_labels, annotations, illustrative, height}
  duo        [{"label": "...", "photo": "...", "focus": [..]}, {...}]  (side-by-side compare)
  handle     default "@tradeved.meme"
  source     small grey fact line bottom-right
  headline_size  default 62
"""
import json
import sys

from PIL import Image, ImageDraw

import tvlib as T

W, H = 1080, 1350
FOOT = 90


def render(spec):
    img = Image.new("RGB", (W, H), T.BLACK)
    d = ImageDraw.Draw(img)
    hs = spec.get("headline_size", 62)
    y = 70
    y = T.draw_rich(d, spec["headline"], (60, y, W - 60, y + 260), size=hs, leading=1.16, max_lines=4)
    if spec.get("setup"):
        y = T.draw_rich(d, spec["setup"], (60, y + 6, W - 60, y + 110), weight="bold", size=40,
                        base=T.LIGHT, leading=1.2) + 4
    y += 24
    layout = spec.get("layout", "photo")
    bottom = H - FOOT
    if layout == "chart_photo":
        c = spec["chart"]
        ch = c.get("height", 380)
        candles = T.synth_series(c["segments"], seed=c.get("seed", 7))
        T.draw_chart(img, (36, y, W - 36, y + ch), candles, title=c.get("title", "NIFTY 50 · 15m"),
                     illustrative=c.get("illustrative", True), day_labels=c.get("day_labels"),
                     annotations=c.get("annotations"), scale=0.9)
        y += ch + 16
    if layout == "duo":
        half = (W - 12) // 2
        lab_h = 70
        for i, side in enumerate(spec["duo"]):
            x = i * (half + 12)
            T.draw_rich(d, side["label"], (x + 10, y, x + half - 10, y + lab_h), weight="black", size=36,
                        valign="middle")
            ph = T.cover(T.load_photo(side["photo"]), half, bottom - y - lab_h, tuple(side.get("focus", (0.5, 0.4))))
            img.paste(ph, (x, y + lab_h))
    else:
        ph = T.cover(T.load_photo(spec["photo"]), W, bottom - y, tuple(spec.get("focus", (0.5, 0.4))))
        img.paste(ph, (0, y))
    T.footer(img, spec.get("handle", "@tradeved.meme"), spec.get("source", ""), h=FOOT)
    return T.save(img, spec["out"])


if __name__ == "__main__":
    for p in sys.argv[1:]:
        spec = json.load(open(p))
        print(render(spec))
