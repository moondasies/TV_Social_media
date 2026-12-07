"""TradeVed shared rendering library (Pillow).

Markup for coloured keywords in any text field:
    {g|25 bps}  -> green #26A65B (up / profit / expectation)
    {r|50 bps}  -> red   #EF5350 (down / loss / shock)
    {y|text}    -> amber #F5B700 (neutral highlight, education only)
    {w|text}    -> white (force)
    {m|text}    -> muted grey
Everything else renders in the block's base colour.
"""
from __future__ import annotations

import math
import random
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"

# ---------------------------------------------------------------- palette
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (38, 166, 91)      # #26A65B  text: profit/up
RED = (239, 83, 80)        # #EF5350  text: loss/down
TEAL = (38, 166, 154)      # #26A69A  up candle
AMBER = (245, 183, 0)
GREY = (138, 138, 138)     # source line
LIGHT = (208, 208, 208)    # setup line
PANEL = (19, 23, 34)       # #131722  chart panel
GRID = (30, 34, 48)        # #1E2230
AXIS = (120, 123, 134)
TITLE = (209, 212, 220)    # #D1D4DC
CARD = (17, 17, 17)        # #111111  card surfaces
CARD_LINE = (40, 40, 40)

COLOURS = {"g": GREEN, "r": RED, "y": AMBER, "w": WHITE, "m": GREY, "t": TEAL}

_WEIGHTS = {
    "black": "Inter-Black.otf",
    "extrabold": "Inter-ExtraBold.otf",
    "bold": "Inter-Bold.otf",
    "semibold": "Inter-SemiBold.otf",
    "medium": "Inter-Medium.otf",
    "regular": "Inter-Regular.otf",
    "anton": "Anton-Regular.ttf",
}
_font_cache: dict = {}


def font(weight: str = "black", size: int = 60) -> ImageFont.FreeTypeFont:
    key = (weight, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(str(FONTS / _WEIGHTS[weight]), size)
    return _font_cache[key]


# ---------------------------------------------------------------- rich text
_SPAN = re.compile(r"\{([a-z])\|([^}]*)\}")


def parse_markup(text: str, base=WHITE):
    """-> list of (word, colour, trailing_space) tokens; '\n' forces a line break."""
    tokens = []
    pos = 0
    pieces = []
    for m in _SPAN.finditer(text):
        if m.start() > pos:
            pieces.append((text[pos:m.start()], base))
        pieces.append((m.group(2), COLOURS.get(m.group(1), base)))
        pos = m.end()
    if pos < len(text):
        pieces.append((text[pos:], base))
    for chunk, col in pieces:
        for part in re.split(r"(\n)", chunk):
            if part == "\n":
                tokens.append(("\n", col, False))
                continue
            words = re.split(r"( +)", part)
            for w in words:
                if not w:
                    continue
                if w.strip() == "":
                    if tokens:
                        word, c, _ = tokens[-1]
                        tokens[-1] = (word, c, True)
                    continue
                tokens.append((w, col, False))
    return tokens


def wrap_tokens(tokens, fnt, max_w):
    space = fnt.getlength(" ")
    lines, line, width = [], [], 0.0
    for tok in tokens:
        word, col, sp = tok
        if word == "\n":
            lines.append(line)
            line, width = [], 0.0
            continue
        w = fnt.getlength(word)
        add = w if not line else w + (space if line[-1][2] else 0)
        if line and width + add > max_w and line[-1][2]:
            lines.append(line)
            line, width = [tok], w
        else:
            line.append(tok)
            width += add
    if line:
        lines.append(line)
    return lines


def line_width(line, fnt):
    space = fnt.getlength(" ")
    w = 0.0
    for i, (word, _, sp) in enumerate(line):
        w += fnt.getlength(word)
        if sp and i < len(line) - 1:
            w += space
    return w


def draw_rich(draw, text, box, weight="black", size=60, base=WHITE, align="center",
              leading=1.18, min_size=30, max_lines=None, valign="top"):
    """Draw markup text inside box=(x0,y0,x1,y1). Auto-shrinks to fit. Returns bottom y."""
    x0, y0, x1, y1 = box
    max_w = x1 - x0
    tokens = parse_markup(text, base)
    s = size
    while True:
        fnt = font(weight, s)
        lines = wrap_tokens(tokens, fnt, max_w)
        lh = int(s * leading)
        total = lh * len(lines)
        fits = total <= (y1 - y0) and all(line_width(l, fnt) <= max_w for l in lines)
        if max_lines and len(lines) > max_lines:
            fits = False
        if fits or s <= min_size:
            break
        s -= 2
    y = y0 if valign == "top" else (y0 + (y1 - y0 - total) // 2 if valign == "middle" else y1 - total)
    space = fnt.getlength(" ")
    for l in lines:
        lw = line_width(l, fnt)
        x = x0 if align == "left" else (x0 + (max_w - lw) / 2 if align == "center" else x1 - lw)
        for i, (word, col, sp) in enumerate(l):
            draw.text((x, y), word, font=fnt, fill=col)
            x += fnt.getlength(word) + (space if sp else 0)
        y += lh
    return y


def measure_rich(text, width, weight="black", size=60, leading=1.18):
    fnt = font(weight, size)
    lines = wrap_tokens(parse_markup(text), fnt, width)
    return int(size * leading) * len(lines)


# ---------------------------------------------------------------- photos
def cover(img: Image.Image, w: int, h: int, focus=(0.5, 0.4)) -> Image.Image:
    """Scale+crop to fill w×h, keeping the focus point (fx,fy in 0..1) in frame."""
    img = img.convert("RGB")
    scale = max(w / img.width, h / img.height)
    nw, nh = math.ceil(img.width * scale), math.ceil(img.height * scale)
    img = img.resize((nw, nh), Image.LANCZOS)
    fx, fy = focus
    left = int(min(max(fx * nw - w / 2, 0), nw - w))
    top = int(min(max(fy * nh - h / 2, 0), nh - h))
    return img.crop((left, top, left + w, top + h))


def load_photo(name: str) -> Image.Image:
    p = Path(name)
    if not p.is_absolute():
        p = ROOT / "assets" / "photos" / name
    return Image.open(p)


# ---------------------------------------------------------------- candles
def synth_series(segments, start=100.0, seed=7):
    """Illustrative OHLC from segments: [{"n":20,"drift":-0.3,"vol":0.4,"gap":0}].

    drift/vol are in % per candle. gap (in %) is applied before the segment's first candle.
    """
    rnd = random.Random(seed)
    out, price = [], start
    for seg in segments:
        price *= 1 + seg.get("gap", 0) / 100
        for i in range(seg["n"]):
            o = price
            c = o * (1 + (seg.get("drift", 0) + rnd.gauss(0, seg.get("vol", 0.3))) / 100)
            hi = max(o, c) * (1 + abs(rnd.gauss(0, seg.get("vol", 0.3) * 0.5)) / 100)
            lo = min(o, c) * (1 - abs(rnd.gauss(0, seg.get("vol", 0.3) * 0.5)) / 100)
            out.append({"o": o, "h": hi, "l": lo, "c": c, "seg": seg.get("label")})
            price = c
    return out


def draw_chart(img, box, candles, title="NIFTY 50 · 30m", illustrative=True,
               day_labels=None, upto=None, annotations=None, scale=1.0, price_axis=None,
               subtitle=None):
    """Draw a TradingView-style dark panel. upto = number of candles to show (animation)."""
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=PANEL)
    W, H = x1 - x0, y1 - y0
    for i in range(1, 6):
        gy = y0 + H * i / 6
        d.line([(x0, gy), (x1, gy)], fill=GRID, width=1)
    for i in range(1, 12):
        gx = x0 + W * i / 12
        d.line([(gx, y0), (gx, y1)], fill=GRID, width=1)
    pad_l, pad_r = int(28 * scale), int((90 if price_axis else 40) * scale)
    pad_t, pad_b = int(110 * scale), int(50 * scale)
    d.text((x0 + 26 * scale, y0 + 22 * scale), title, font=font("bold", int(30 * scale)), fill=TITLE)
    sub = subtitle if subtitle is not None else ("Illustrative chart" if illustrative else "")
    if sub:
        d.text((x0 + 26 * scale, y0 + 60 * scale), sub, font=font("medium", int(19 * scale)), fill=AXIS)
    n = len(candles)
    show = candles[: (n if upto is None else max(0, min(n, int(upto))))]
    hi = max(c["h"] for c in candles)
    lo = min(c["l"] for c in candles)
    rng = (hi - lo) or 1
    cx0, cx1 = x0 + pad_l, x1 - pad_r
    cy0, cy1 = y0 + pad_t, y1 - pad_b
    step = (cx1 - cx0) / n
    body = max(3, step * 0.62)

    def Y(v):
        return cy1 - (v - lo) / rng * (cy1 - cy0)

    for i, c in enumerate(show):
        cx = cx0 + step * (i + 0.5)
        col = TEAL if c["c"] >= c["o"] else RED
        d.line([(cx, Y(c["h"])), (cx, Y(c["l"]))], fill=col, width=max(1, int(2 * scale)))
        top, bot = sorted([Y(c["o"]), Y(c["c"])])
        if bot - top < 2:
            bot = top + 2
        d.rectangle([cx - body / 2, top, cx + body / 2, bot], fill=col)
    if price_axis:
        f = font("medium", int(17 * scale))
        for k in range(5):
            v = lo + rng * k / 4
            d.text((x1 - pad_r + 10 * scale, Y(v) - 10 * scale), price_axis.format(v), font=f, fill=AXIS)
    if day_labels:
        f = font("medium", int(17 * scale))
        for idx, lab in day_labels:
            cx = cx0 + step * (idx + 0.5)
            d.text((cx, y1 - 32 * scale), lab, font=f, fill=AXIS, anchor="mt")
    for a in annotations or []:
        if upto is not None and upto < a.get("after", 0):
            continue
        i = min(a["at"], n - 1)
        cx = cx0 + step * (i + 0.5)
        ay = Y(candles[i]["h"]) - a.get("dy", 60) * scale
        col = COLOURS.get(a.get("colour", "g"), GREEN)
        d.text((cx + a.get("dx", 0) * scale, ay), a["text"], font=font("black", int(a.get("size", 26) * scale)),
               fill=col, anchor=a.get("anchor", "mm"))
    return Y


# ---------------------------------------------------------------- frame bits
def footer(img, handle="@tradeved.meme", source="", h=90, y=None, size=27):
    d = ImageDraw.Draw(img)
    W, H = img.size
    y = H - h if y is None else y
    d.rectangle([0, y, W, H], fill=BLACK)
    cy = y + h / 2
    d.text((36, cy), handle, font=font("bold", size), fill=WHITE, anchor="lm")
    if source:
        fs = 20
        f = font("medium", fs)
        maxw = W - 72 - font("bold", size).getlength(handle) - 40
        while f.getlength(source) > maxw and fs > 14:
            fs -= 1
            f = font("medium", fs)
        d.text((W - 36, cy), source, font=f, fill=GREY, anchor="rm")


def save(img, path, quality=88):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    img = img.convert("RGB")
    if path.suffix.lower() in (".jpg", ".jpeg"):
        img.save(path, quality=quality, optimize=True, progressive=True)
    else:
        img.save(path, optimize=True)
    return path


def rounded(draw, box, r, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def soft_shadow(img, box, r=24, blur=30, opacity=140):
    sh = Image.new("L", img.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle(box, radius=r, fill=opacity)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    img.paste(Image.new("RGB", img.size, BLACK), (0, 0), sh)
