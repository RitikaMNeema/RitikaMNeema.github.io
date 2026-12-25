#!/usr/bin/env python3
"""Regenerate og-image.png, the 1200x630 link-preview card.

Run from the repo root:

    /opt/anaconda3/bin/python tools/make-og-image.py

Needs Pillow. The system python3 on this machine does not have it; the
anaconda one does. Writes og-image.png next to index.html, overwriting it.

The particle field uses a fixed seed, so re-running with no edits gives a
byte-identical image. Change the seed for a different arrangement.

Edit NAME, ROLE, LINE1, LINE2, CHIPS, URL and FOOTER_RIGHT below to change
the copy. If you change the image at all, re-run it and commit the PNG --
index.html points at https://ritikamneema.github.io/og-image.png, and
LinkedIn caches that URL, so a Featured link has to be removed and re-added
before the new card shows up.
"""

import math, random
from PIL import Image, ImageDraw, ImageFont

NAME         = "Ritika Neema"
ROLE         = "Data & AI Engineer"
LINE1        = "Production pipelines, and the AI that reads their output."
LINE2        = "Lakehouse \u00b7 Streaming \u00b7 Governed multi-agent systems \u00b7 Evaluation"
CHIPS        = ["Iceberg", "Spark", "Airflow", "dbt", "Kafka", "LangGraph", "RAG"]
URL          = "ritikamneema.github.io"
FOOTER_RIGHT = "MS Applied Data Intelligence \u00b7 SJSU 2027"
SEED         = 266
OUT          = "og-image.png"

W, H = 1200, 630
INK   = (15, 15, 19)
PAPER = (250, 250, 247)
LIME  = (200, 245, 58)
COLORS = [(200,245,58),(123,92,240),(240,58,123),(58,240,229),(245,130,58)]

img = Image.new("RGB", (W, H), INK)
d = ImageDraw.Draw(img, "RGBA")

# --- particle field, echoing the site's canvas background ---
random.seed(SEED)
pts = [(random.uniform(0, W), random.uniform(0, H)) for _ in range(90)]
for i in range(len(pts)):
    for j in range(i + 1, len(pts)):
        dx, dy = pts[i][0]-pts[j][0], pts[i][1]-pts[j][1]
        dist = math.hypot(dx, dy)
        if dist < 130:
            a = int((1 - dist/130) * 38)
            d.line([pts[i], pts[j]], fill=(200,245,58,a), width=1)
for k,(x,y) in enumerate(pts):
    r = random.uniform(1.2, 2.8)
    c = COLORS[k % len(COLORS)]
    d.ellipse([x-r, y-r, x+r, y+r], fill=c + (random.randint(60,150),))

# --- lime glow, top-left, like the hero ---
glow = Image.new("RGBA", (W, H), (0,0,0,0))
gd = ImageDraw.Draw(glow)
for i in range(70, 0, -1):
    gd.ellipse([-320 - i*5, -300 - i*4, 560 + i*5, 380 + i*4],
               fill=(200, 245, 58, 1))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")

F = lambda p, s, idx=0: ImageFont.truetype(p, s, index=idx)
HEL_B = "/System/Library/Fonts/Helvetica.ttc"
MONO  = "/System/Library/Fonts/Menlo.ttc"
f_name = F(HEL_B, 92, 1)
f_role = F(HEL_B, 52, 1)
f_sub  = F(HEL_B, 27, 0)
f_mono = F(MONO, 21, 1)
f_tag  = F(MONO, 19, 0)

M = 84
y = 128

d.text((M, y), NAME, font=f_name, fill=PAPER); y += 112
d.text((M, y), ROLE, font=f_role, fill=LIME); y += 86

d.line([M, y, M + 62, y], fill=LIME, width=3); y += 30
d.text((M, y), LINE1, font=f_sub, fill=(255,255,255,150)); y += 40
d.text((M, y), LINE2, font=f_sub, fill=(255,255,255,110))

# --- chips row ---
cy = 470
cx = M
for label in CHIPS:
    tw = d.textlength(label, font=f_tag)
    d.rounded_rectangle([cx, cy, cx + tw + 30, cy + 40], radius=8,
                        fill=(255,255,255,16))
    d.text((cx + 15, cy + 10), label, font=f_tag, fill=(255,255,255,165))
    cx += tw + 30 + 11

# --- footer rule + url ---
d.line([M, 556, W - M, 556], fill=(255,255,255,26), width=1)
d.text((M, 578), URL, font=f_mono, fill=LIME)
right = FOOTER_RIGHT
d.text((W - M - d.textlength(right, font=f_tag), 581), right,
       font=f_tag, fill=(255,255,255,105))

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, img.size)
