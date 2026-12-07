#!/usr/bin/env python3
"""Chart + reaction reel (1080×1920, 30 fps, H.264/AAC) from a JSON spec.

Usage: python3 tools/make_reel.py spec.json

Spec keys:
  out            output .mp4
  headline       markup (shown from frame 1, the hook)
  chart          {title, segments, seed, day_labels, annotations, illustrative}
  teaser         grey line shown under the chart until the reveal (fills the frame, builds tension)
  reveal         {label (markup), photo, focus, colour_base}
  source         footer fact line
  duration       seconds (default 8)
  draw_until     seconds by which all candles are drawn (default 3.6)
  reveal_at      seconds for photo punch-in + boom (default 4.0)
  whoosh_at      seconds (default reveal_at - 0.45)
  handle         default "@tradeved.meme"
Frames are piped straight to ffmpeg (nothing written to disk except the final MP4).
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

import sfx
import tvlib as T

W, H, FPS = 1080, 1920, 30


def ease_out_back(x):
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def build(spec):
    dur = spec.get("duration", 8.0)
    draw_until = spec.get("draw_until", 3.6)
    reveal_at = spec.get("reveal_at", 4.0)
    whoosh_at = spec.get("whoosh_at", reveal_at - 0.45)
    c = spec["chart"]
    candles = T.synth_series(c["segments"], seed=c.get("seed", 7))
    n = len(candles)

    # static base: headline + footer
    base = Image.new("RGB", (W, H), T.BLACK)
    d = ImageDraw.Draw(base)
    hy = T.draw_rich(d, spec["headline"], (50, 150, W - 50, 420), size=spec.get("headline_size", 74),
                     leading=1.14, max_lines=3, valign="bottom")
    T.footer(base, spec.get("handle", "@tradeved.meme"), spec.get("source", ""), h=80, size=28)
    chart_top = 450
    chart_box = (32, chart_top, W - 32, chart_top + 700)
    label_y = chart_box[3] + 24
    photo_top = label_y + 86
    photo_h = H - 80 - photo_top

    photo = T.cover(T.load_photo(spec["reveal"]["photo"]), W, photo_h, tuple(spec["reveal"].get("focus", (0.5, 0.35))))

    total = int(dur * FPS)
    proc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", spec["_wav"], "-c:v", "libx264", "-preset", "medium", "-crf", "23",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", spec["out"]],
        stdin=subprocess.PIPE)
    events = []
    last_shown = 0
    for f in range(total):
        t = f / FPS
        img = base.copy()
        upto = n if t >= draw_until else max(1, int(n * (t / draw_until) ** 0.9) + 1)
        upto = min(upto, n)
        if upto > last_shown and t < draw_until and upto % 2 == 0:
            events.append((t, "tick", 0.35))
        last_shown = upto
        T.draw_chart(img, chart_box, candles, title=c.get("title", "NIFTY 50 · 30m"),
                     illustrative=c.get("illustrative", True), day_labels=c.get("day_labels"),
                     annotations=c.get("annotations"), upto=upto, scale=1.0)
        dd = ImageDraw.Draw(img)
        if t < reveal_at and spec.get("teaser"):
            blink = 0.55 + 0.45 * abs(((t * 1.6) % 2) - 1)
            g = int(150 * blink)
            T.draw_rich(dd, spec["teaser"], (60, photo_top + photo_h // 2 - 60, W - 60, photo_top + photo_h // 2 + 60),
                        weight="black", size=52, base=(g, g, g), valign="middle")
        if t >= reveal_at:
            p = min(1.0, (t - reveal_at) / 0.22)
            s = 0.82 + 0.18 * ease_out_back(p)
            pw, ph = int(W * s), int(photo_h * s)
            ph_img = photo.resize((pw, ph), Image.LANCZOS)
            cx, cy = W // 2, photo_top + photo_h // 2
            # crop if scaled above 1
            box = (cx - pw // 2, cy - ph // 2)
            if s > 1:
                ox, oy = (pw - W) // 2, (ph - photo_h) // 2
                ph_img = ph_img.crop((ox, oy, ox + W, oy + photo_h))
                box = (0, photo_top)
            img.paste(ph_img, box)
            T.draw_rich(dd, spec["reveal"]["label"], (40, label_y, W - 40, label_y + 80), weight="black", size=52,
                        base=T.COLOURS.get(spec["reveal"].get("colour_base", "g"), T.GREEN), valign="middle")
            if t - reveal_at < 2 / FPS:  # 2-frame white flash
                flash = Image.new("RGB", (W, H), T.WHITE)
                img = Image.blend(img, flash, 0.55 if t - reveal_at < 1 / FPS else 0.25)
        proc.stdin.write(img.tobytes())
    events += [(whoosh_at, "whoosh", 0.8), (reveal_at, "boom", 1.0)]
    for t0, name, g in spec.get("extra_sfx", []):
        events.append((t0, name, g))
    proc.stdin.close()
    return proc, events


def render(spec):
    Path(spec["out"]).parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        # pass 1 computes SFX timeline cheaply (same maths as frame loop)
        dur = spec.get("duration", 8.0)
        draw_until = spec.get("draw_until", 3.6)
        reveal_at = spec.get("reveal_at", 4.0)
        n = len(T.synth_series(spec["chart"]["segments"], seed=spec["chart"].get("seed", 7)))
        events, last = [], 0
        for f in range(int(dur * FPS)):
            t = f / FPS
            upto = n if t >= draw_until else min(n, max(1, int(n * (t / draw_until) ** 0.9) + 1))
            if upto > last and t < draw_until and upto % 2 == 0:
                events.append((t, "tick", 0.35))
            last = upto
        events += [(spec.get("whoosh_at", reveal_at - 0.45), "whoosh", 0.8), (reveal_at, "boom", 1.0)]
        events += [tuple(e) for e in spec.get("extra_sfx", [])]
        wav = str(Path(td) / "sfx.wav")
        sfx.mix(events, dur, wav)
        spec = dict(spec, _wav=wav)
        proc, _ = build(spec)
        if proc.wait() != 0:
            raise SystemExit("ffmpeg failed")
    return spec["out"]


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(render(json.load(open(p))))
