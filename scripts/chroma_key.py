# -*- coding: utf-8 -*-
# Chroma-key #FF00FF backgrounds to transparency for IG poster cut-outs.
#
# Usage:  python chroma_key.py <src.png> <dst.png>
#
# The pipeline asks ChatGPT for cut-out subjects on a flat magenta (#FF00FF)
# background; this keys that magenta out to transparency so the subject can be
# dropped onto any layout.
import sys
from PIL import Image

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
    if len(sys.argv) != 3:
        print("usage: python chroma_key.py <src.png> <dst.png>")
        sys.exit(1)
    im = key_magenta(Image.open(sys.argv[1]))
    im.save(sys.argv[2])
    print(f"keyed  {sys.argv[2]}  {im.size}")
