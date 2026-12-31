#!/usr/bin/env python3
"""Makes the still renders for the products page. Run from the repo root: python3 tools/products/stills.py <page folder>
Each picture gets two crops for the page (<id>-800.webp, <id>-1600.webp) and the whole picture for the viewer (<id>.webp)."""
import os, sys
from PIL import Image
OUT = (sys.argv[1] if len(sys.argv) > 1 else 'products') + '/stills/'
os.makedirs(OUT, exist_ok=True)
# id: file in media/, frame to keep first (pixels cut off right and bottom), crop on the page as x, y, width, height in shares of the picture
P = {
 'clasp': ('pink-bracelet-clasp', 0, (0, 0, 1, 1)),
 'lipstick': ('render-lip-stick', 0, (.13, 0, .7143, 1)),
 'capsules': ('render-vidaglow', 0, (0, .02, 1, .8)),
 'gold-tube': ('render-elpis-gold', 6, (0, .06, 1, .8)),
 'bracelet-clear': ('render-bracelet-clear', 0, (0, .17, 1, .6667)),
 'bracelet-blue': ('render-bracelet-light-blue', 0, (0, .17, 1, .6667)),
 'bracelet-pink': ('pink-bracelet', 0, (0, .17, 1, .6667)),
}
for i, (f, cut, (x, y, w, h)) in P.items():
    im = Image.open(f'media/{f}.jpg').convert('RGB')
    im = im.crop((0, 0, im.width - cut, im.height - cut))
    full = im.copy(); full.thumbnail((2000, 2000), Image.LANCZOS); full.save(f'{OUT}{i}.webp', quality=88, method=6)
    c = im.crop((round(x*im.width), round(y*im.height), round((x+w)*im.width), round((y+h)*im.height)))
    for s in (800, 1600):
        t = c.copy(); t.thumbnail((s, 9999), Image.LANCZOS); t.save(f'{OUT}{i}-{s}.webp', quality=84, method=6)
    print(i, c.size, full.size)
