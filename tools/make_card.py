#!/usr/bin/env python3
"""Cards & carousels for news / education / main / blog, from a JSON spec.

Usage: python3 tools/make_card.py spec.json

spec.type:
  "news_morning"  1080×1350 single card: kicker, headline, stat tiles, watch-list, optional photo band
  "carousel"      N×1080×1350 slides (news explainer, education); writes out_dir/01.jpg ...
  "feature"       1080×1350 main/brand feature card: photo, headline, bullets, CTA pill
  "blog_featured" 1200×630 blog hero image
Common keys: handle, source, accent ("g"|"y"|"r"), out / out_dir.

Carousel slide kinds (slides[].kind):
  cover   {kicker, title, sub, photo?, focus?}
  points  {title, points:[markup...]}
  stat    {big, label, note}
  chart   {title, chart:{title, segments, seed, day_labels, annotations}, caption}
  compare {title, left:{head, lines[]}, right:{head, lines[]}}
  cta     {title, sub, button}
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import tvlib as T

W, H = 1080, 1350


def _kicker(d, text, x, y, colour):
    f = T.font("extrabold", 26)
    w = f.getlength(text) + 36
    T.rounded(d, (x, y, x + w, y + 48), 24, fill=colour)
    d.text((x + 18, y + 24), text, font=f, fill=T.BLACK, anchor="lm")
    return y + 48


def _page(d, i, n, accent):
    if n <= 1:
        return
    f = T.font("bold", 24)
    d.text((W - 48, 60), f"{i}/{n}", font=f, fill=T.GREY, anchor="rm")
    # progress dots
    x = 48
    for k in range(n):
        col = accent if k < i else (60, 60, 60)
        d.rounded_rectangle((x, 52, x + 36, 60), 4, fill=col)
        x += 44


def _vcenter(img, y0, y1, top, bottom):
    """Move the strip [y0,y1) so it is vertically centred in [top,bottom)."""
    y0, y1 = int(y0), int(y1)
    h = y1 - y0
    if h <= 0 or h >= bottom - top:
        return
    strip = img.crop((0, y0, W, y1))
    ImageDraw.Draw(img).rectangle((0, y0, W, y1), fill=T.BLACK)
    ny = int(top + (bottom - top - h) / 2)
    img.paste(strip, (0, ny))


def _footer(img, spec, swipe=False):
    T.footer(img, spec.get("handle", "@tradewith.news"), spec.get("source", ""), h=90)
    if swipe:
        d = ImageDraw.Draw(img)
        d.text((W - 40, H - 120), "swipe →", font=T.font("bold", 24), fill=T.GREY, anchor="rm")


# ---------------------------------------------------------------- news morning card
def news_morning(spec):
    acc = T.COLOURS.get(spec.get("accent", "g"))
    img = Image.new("RGB", (W, H), T.BLACK)
    d = ImageDraw.Draw(img)
    y = _kicker(d, spec.get("kicker", "MORNING BRIEF"), 48, 56, acc)
    d.text((W - 48, 80), spec.get("date", ""), font=T.font("bold", 26), fill=T.GREY, anchor="rm")
    c0 = y + 34
    y = T.draw_rich(d, spec["headline"], (48, c0, W - 48, c0 + 340), size=74, align="left", max_lines=4,
                    leading=1.1)
    y += 24
    if spec.get("photo"):
        ph = T.cover(T.load_photo(spec["photo"]), W - 96, 300, tuple(spec.get("focus", (0.5, 0.4))))
        img.paste(ph, (48, y))
        y += 300 + 24
    tiles = spec.get("tiles", [])
    if tiles:
        cols = 2
        tw = (W - 96 - 20) // cols
        th = 176
        for k, t in enumerate(tiles):
            cx = 48 + (k % cols) * (tw + 20)
            cy = y + (k // cols) * (th + 20)
            T.rounded(d, (cx, cy, cx + tw, cy + th), 18, fill=T.CARD, outline=T.CARD_LINE)
            d.text((cx + 26, cy + 26), t["label"], font=T.font("semibold", 28), fill=T.GREY)
            d.text((cx + 26, cy + 70), t["value"], font=T.font("black", 56), fill=T.WHITE)
            if t.get("change"):
                col = T.GREEN if t["change"].strip().startswith("+") else (T.RED if t["change"].strip().startswith(("-", "−")) else T.GREY)
                d.text((cx + tw - 24, cy + 40), t["change"], font=T.font("bold", 30), fill=col, anchor="rm")
        y += ((len(tiles) + 1) // 2) * (th + 20) + 6
    if spec.get("watch"):
        d.text((48, y + 10), spec.get("watch_title", "WHAT TO WATCH TODAY"), font=T.font("extrabold", 28), fill=acc)
        y += 60
        for line in spec["watch"]:
            d.ellipse((52, y + 18, 66, y + 32), fill=acc)
            y = T.draw_rich(d, line, (88, y, W - 48, y + 130), weight="semibold", size=36, align="left",
                            leading=1.25) + 14
    if spec.get("photo_bottom"):
        ph_top = int(y + 20)
        ph_h = H - 90 - ph_top
        if ph_h > 300:
            img.paste(T.cover(T.load_photo(spec["photo_bottom"]), W, ph_h, tuple(spec.get("focus", (0.5, 0.4)))), (0, ph_top))
    else:
        _vcenter(img, c0, y, c0, H - 110)
    _footer(img, spec)
    return T.save(img, spec["out"])


# ---------------------------------------------------------------- carousel
def _slide(spec, s, i, n):
    acc = T.COLOURS.get(spec.get("accent", "g"))
    img = Image.new("RGB", (W, H), T.BLACK)
    d = ImageDraw.Draw(img)
    _page(d, i, n, acc)
    kind = s["kind"]
    top = 110
    bottom = H - 120
    if kind == "cover":
        y = top + 20
        if s.get("kicker"):
            y = _kicker(d, s["kicker"], 48, y, acc) + 30
        limit = bottom - (420 if s.get("photo") else 140)
        y = T.draw_rich(d, s["title"], (48, y, W - 48, limit), size=s.get("size", 84), align="left",
                        leading=1.08, max_lines=5)
        if s.get("sub"):
            y = T.draw_rich(d, s["sub"], (48, y + 16, W - 48, y + 140), weight="bold", size=40, base=T.LIGHT,
                            align="left")
        if not s.get("photo"):
            _vcenter(img, top + 20, y, top, bottom)
        if s.get("photo"):
            ph_top = y + 40
            ph_h = H - 90 - ph_top
            ph = T.cover(T.load_photo(s["photo"]), W, ph_h, tuple(s.get("focus", (0.5, 0.4))))
            img.paste(ph, (0, ph_top))
    elif kind == "points":
        y0 = top + 20
        y = T.draw_rich(d, s["title"], (48, y0, W - 48, top + 300), size=68, align="left", leading=1.1)
        y += 40
        for k, p in enumerate(s["points"]):
            num = f"{k + 1:02d}" if s.get("numbered", True) else "•"
            d.text((48, y + 4), num, font=T.font("black", 44), fill=acc)
            y = T.draw_rich(d, p, (140, y, W - 48, y + 260), weight="semibold", size=s.get("size", 44),
                            align="left", leading=1.28, min_size=28) + 44
        _vcenter(img, y0, y, top, bottom)
    elif kind == "stat":
        y0 = y = top + 20
        y = T.draw_rich(d, s["big"], (48, y, W - 48, y + 340), size=170, base=acc, align="left", leading=1.0,
                        max_lines=2, min_size=90)
        y = T.draw_rich(d, s["label"], (48, y + 20, W - 48, y + 300), size=56, align="left", leading=1.12)
        if s.get("note"):
            y = T.draw_rich(d, s["note"], (48, y + 30, W - 48, bottom), weight="medium", size=36, base=T.LIGHT,
                            align="left", leading=1.3)
        _vcenter(img, y0, y, top, bottom)
    elif kind == "chart":
        y = T.draw_rich(d, s["title"], (48, top + 20, W - 48, top + 240), size=58, align="left", leading=1.1)
        c = s["chart"]
        candles = T.synth_series(c["segments"], seed=c.get("seed", 7))
        T.draw_chart(img, (36, y + 30, W - 36, y + 30 + 620), candles, title=c.get("title", ""),
                     illustrative=c.get("illustrative", True), day_labels=c.get("day_labels"),
                     annotations=c.get("annotations"), scale=1.0, subtitle=c.get("subtitle"))
        y_end = y + 650
        if s.get("caption"):
            y_end = T.draw_rich(d, s["caption"], (48, y + 680, W - 48, bottom), weight="semibold", size=40,
                                base=T.LIGHT, align="left", leading=1.28)
        _vcenter(img, top + 20, y_end, top, bottom)
    elif kind == "compare":
        y = T.draw_rich(d, s["title"], (48, top + 20, W - 48, top + 260), size=68, align="left", leading=1.1)
        y += 40
        cw = (W - 96 - 24) // 2
        sides = [s["left"], s["right"]]
        hmax = max(110 + sum(T.measure_rich(l, cw - 56, "semibold", 36, 1.25) + 30 for l in sd["lines"]) for sd in sides)
        for k, side in enumerate(sides):
            x = 48 + k * (cw + 24)
            T.rounded(d, (x, y, x + cw, y + hmax), 22, fill=T.CARD, outline=T.CARD_LINE)
            col = T.COLOURS.get(side.get("colour", "r" if k == 0 else "g"))
            d.text((x + 28, y + 30), side["head"], font=T.font("black", 44), fill=col)
            yy = y + 110
            for line in side["lines"]:
                yy = T.draw_rich(d, line, (x + 28, yy, x + cw - 28, yy + 200), weight="semibold", size=36,
                                 align="left", leading=1.25, min_size=24) + 30
        _vcenter(img, top + 20, y + hmax, top, bottom)
    elif kind == "cta":
        y0 = y = top + 20
        y = T.draw_rich(d, s["title"], (48, y, W - 48, y + 400), size=76, align="left", leading=1.08)
        if s.get("sub"):
            y = T.draw_rich(d, s["sub"], (48, y + 24, W - 48, y + 300), weight="bold", size=38, base=T.LIGHT,
                            align="left", leading=1.25)
        if s.get("button"):
            f = T.font("black", 38)
            bw = f.getlength(s["button"]) + 80
            T.rounded(d, (48, y + 50, 48 + bw, y + 140), 45, fill=acc)
            d.text((48 + 40, y + 95), s["button"], font=f, fill=T.BLACK, anchor="lm")
            y += 140
        _vcenter(img, y0, y, top, bottom)
    _footer(img, spec, swipe=(i < n and kind != "cta"))
    return img


def carousel(spec):
    out_dir = Path(spec["out_dir"])
    slides = spec["slides"]
    paths = []
    for i, s in enumerate(slides, 1):
        paths.append(T.save(_slide(spec, s, i, len(slides)), out_dir / f"{i:02d}.jpg"))
    return paths


# ---------------------------------------------------------------- main feature card
def feature(spec):
    acc = T.COLOURS.get(spec.get("accent", "g"))
    img = Image.new("RGB", (W, H), T.BLACK)
    d = ImageDraw.Draw(img)
    ph_h = spec.get("photo_h", 700)
    ph = T.cover(T.load_photo(spec["photo"]), W, ph_h, tuple(spec.get("focus", (0.5, 0.4))))
    img.paste(ph, (0, 0))
    # fade photo into black
    grad = Image.new("L", (1, 200))
    for k in range(200):
        grad.putpixel((0, k), int(255 * (k / 199) ** 1.4))
    img.paste(Image.new("RGB", (W, 200), T.BLACK), (0, ph_h - 200), grad.resize((W, 200)))
    y = ph_h - 60
    if spec.get("kicker"):
        y = _kicker(d, spec["kicker"], 48, y - 30, acc) + 20
    y = T.draw_rich(d, spec["headline"], (48, y, W - 48, y + 280), size=74, align="left", leading=1.08, max_lines=3)
    y += 20
    for b in spec.get("bullets", []):
        d.text((50, y + 2), "✓", font=T.font("black", 38), fill=acc)
        y = T.draw_rich(d, b, (104, y, W - 48, y + 120), weight="semibold", size=38, align="left",
                        leading=1.25) + 16
    if spec.get("button"):
        f = T.font("black", 36)
        bw = f.getlength(spec["button"]) + 80
        by = min(y + 30, H - 90 - 110)
        T.rounded(d, (48, by, 48 + bw, by + 86), 43, fill=acc)
        d.text((88, by + 43), spec["button"], font=f, fill=T.BLACK, anchor="lm")
    T.footer(img, spec.get("handle", "@tradewith.main"), spec.get("source", ""), h=90)
    return T.save(img, spec["out"])


# ---------------------------------------------------------------- blog featured
def blog_featured(spec):
    BW, BH = 1200, 630
    img = Image.new("RGB", (BW, BH), T.BLACK)
    d = ImageDraw.Draw(img)
    if spec.get("photo"):
        ph = T.cover(T.load_photo(spec["photo"]), 520, BH, tuple(spec.get("focus", (0.5, 0.4))))
        img.paste(ph, (BW - 520, 0))
        grad = Image.new("L", (160, 1))
        for k in range(160):
            grad.putpixel((k, 0), int(255 * (1 - k / 159)))
        img.paste(Image.new("RGB", (160, BH), T.BLACK), (BW - 520, 0), grad.resize((160, BH)))
    elif spec.get("chart"):
        c = spec["chart"]
        T.draw_chart(img, (BW - 540, 40, BW - 40, BH - 40), T.synth_series(c["segments"], seed=c.get("seed", 7)),
                     title=c.get("title", ""), scale=0.8, day_labels=c.get("day_labels"))
    acc = T.COLOURS.get(spec.get("accent", "g"))
    y = _kicker(d, spec.get("kicker", "TRADEVED BLOG"), 56, 60, acc)
    T.draw_rich(d, spec["title"], (56, y + 30, 660, BH - 110), size=62, align="left", leading=1.08, min_size=36)
    d.text((56, BH - 60), "tradeved.com", font=T.font("bold", 28), fill=T.GREY, anchor="lm")
    return T.save(img, spec["out"])


TYPES = {"news_morning": news_morning, "carousel": carousel, "feature": feature, "blog_featured": blog_featured}

if __name__ == "__main__":
    for p in sys.argv[1:]:
        spec = json.load(open(p))
        print(TYPES[spec["type"]](spec))
