# -*- coding: utf-8 -*-
# Chroma-key #FF00FF backgrounds to transparency for IG poster cut-outs.
import os, shutil
from PIL import Image

SRC = r"S:\SALES AND MARKETING - INTERN\Interns\Ji Li\Dry products\IG Calendar July 2026\You Know How\July 2026"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets-jul26")
os.makedirs(OUT, exist_ok=True)

# (source file, output name, needs chroma key)
FILES = [
    ("ChatGPT Image 2026年6月12日 11_20_12.png", "blendy-unsweetened-hero.png", False),
    ("ChatGPT Image 2026年6月12日 13_25_23.png", "mayo-salad-cut.png",          True),
    ("ChatGPT Image 2026年6月12日 13_59_20.png", "tumix-curry-cut.png",         True),
    ("ChatGPT Image 2026年6月12日 14_00_47.png", "hondashi-miso-hero.png",      False),
    ("ChatGPT Image 2026年6月12日 14_08_17.png", "blendy-latte-cut.png",        True),
    ("ChatGPT Image 2026年6月12日 14_10_06.png", "seriaji-nasigoreng-hero.png", False),
    ("ChatGPT Image 2026年6月12日 14_23_30.png", "ajishio-steak-cut.png",       True),
    ("ChatGPT Image 2026年6月12日 14_29_40.png", "msg-noodle-cut.png",          True),
    ("ChatGPT Image 2026年6月12日 14_31_48.png", "msg-friedrice-cut.png",       True),
    ("ChatGPT Image 2026年6月12日 14_34_01.png", "blendy-iced-cut.png",         True),
    ("ChatGPT Image 2026年6月12日 14_39_28.png", "blendy-hot-cut.png",          True),
    ("ChatGPT Image 2026年6月12日 14_41_39.png", "blendy-premium-bg.png",       False),
]

# Alpha ramp: distance to pure magenta in RGB. <NEAR fully transparent,
# >FAR fully opaque, linear in between. Despill partial pixels.
NEAR, FAR = 60, 140

def key_magenta(img):
    img = img.convert("RGBA")
    px = img.load()
    w, h = img.size
    span = FAR - NEAR
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            dr, dg, db = r - 255, g - 0, b - 255
            d = (dr * dr + dg * dg + db * db) ** 0.5
            if d <= NEAR:
                px[x, y] = (0, 0, 0, 0)
            elif d < FAR:
                alpha = int(255 * (d - NEAR) / span)
                # despill: pull R/B down toward G to kill magenta fringe
                nr = min(r, g + (r - g) // 2)
                nb = min(b, g + (b - g) // 2)
                px[x, y] = (nr, g, nb, min(a, alpha))
    return img

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 3:
        # single-file mode: chroma_key.py <src.png> <dst.png>
        im = key_magenta(Image.open(sys.argv[1]))
        im.save(sys.argv[2])
        print(f"keyed  {sys.argv[2]}  {im.size}")
    else:
        # original July 2026 batch
        for src_name, out_name, needs_key in FILES:
            src = os.path.join(SRC, src_name)
            dst = os.path.join(OUT, out_name)
            if needs_key:
                im = key_magenta(Image.open(src))
                im.save(dst)
                print(f"keyed  {out_name}  {im.size}")
            else:
                shutil.copy2(src, dst)
                print(f"copied {out_name}")
        print("done ->", OUT)
