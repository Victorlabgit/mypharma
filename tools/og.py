#!/usr/bin/env python3
"""Image de partage 1200x630 : python3 tools/og.py <slug> "<titre h1>" ["<kicker>"]
Écrit docs/img/og/<slug>.jpg (identité du site : crème, croix verte lumineuse, titre serif)."""
import sys, os, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build import BRAND
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
if not os.path.exists(SANS):
    SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def cross(d, cx, cy, s, fill):
    a = s / 3
    d.polygon([(cx-a/2,cy-s/2),(cx+a/2,cy-s/2),(cx+a/2,cy-a/2),(cx+s/2,cy-a/2),(cx+s/2,cy+a/2),(cx+a/2,cy+a/2),
               (cx+a/2,cy+s/2),(cx-a/2,cy+s/2),(cx-a/2,cy+a/2),(cx-s/2,cy+a/2),(cx-s/2,cy-a/2),(cx-a/2,cy-a/2)], fill=fill)

def main(slug, titre, kicker="LE JOURNAL"):
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), "#f6f1e8"); d = ImageDraw.Draw(im)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(int(246 - 20*y/H), int(241 - 22*y/H), int(232 - 26*y/H)))
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cross(ImageDraw.Draw(g), 1060, 120, 120, (47, 212, 124, 255))
    glow = g.filter(ImageFilter.GaussianBlur(20)); im.paste(glow, (0, 0), glow); im.paste(g, (0, 0), g)
    d.text((80, 80), kicker.upper(), font=ImageFont.truetype(SANS, 26), fill="#1f5c44")
    size = 64
    while True:
        f = ImageFont.truetype(SERIF, size)
        lines = textwrap.wrap(titre, width=max(12, int(1700 / size)))
        if len(lines) <= 4 or size <= 40: break
        size -= 4
    y = 140
    for l in lines[:5]:
        d.text((80, y), l, font=f, fill="#17281f"); y += int(size * 1.22)
    d.text((80, H - 80), BRAND, font=ImageFont.truetype(SANS, 28), fill="#5d6b63")
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "img", "og", f"{slug}.jpg")
    im.save(out, quality=80, optimize=True); print(out)

if __name__ == "__main__":
    main(*sys.argv[1:])
