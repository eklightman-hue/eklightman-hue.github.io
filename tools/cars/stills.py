#!/usr/bin/env python3
"""Makes the still renders for the cars page. Run from the repo root: python3 tools/cars/stills.py <page folder>
Each picture gets two crops for the page (<id>-800.webp, <id>-1600.webp) and the whole picture for the viewer (<id>.webp)."""
import os, sys
from PIL import Image
OUT = (sys.argv[1] if len(sys.argv) > 1 else 'cars') + '/stills/'
os.makedirs(OUT, exist_ok=True)
# id: file in media/, crop on the page as x, y, width, height in shares of the picture
P = {
 'wheel': ('trackhawk-06-port-detail', (.2, .49, .8, .3375)),
 'colors': ('trackhawk-03-mountain-line-up', (0, .43, 1, .4219)),
 'mountain-front': ('trackhawk-01-mountain-front', (0, .23, 1, .75)),
 'port-front': ('trackhawk-04-port-front', (0, .15, 1, .75)),
 'mountain-rear': ('trackhawk-02-mountain-rear', (0, 0, 1, 1)),
 'port-rear': ('trackhawk-05-port-rear', (0, 0, 1, 1)),
 'port-side': ('trackhawk-07-port-backlight', (0, 0, 1, 1)),
}
for i, (f, (x, y, w, h)) in P.items():
    im = Image.open(f'media/{f}.jpg').convert('RGB')
    full = im.copy(); full.thumbnail((1500, 2000), Image.LANCZOS); full.save(f'{OUT}{i}.webp', quality=86, method=6)
    c = im.crop((round(x*im.width), round(y*im.height), round((x+w)*im.width), round((y+h)*im.height)))
    for s in (800, 1600):
        t = c.copy(); t.thumbnail((s, 9999), Image.LANCZOS); t.save(f'{OUT}{i}-{s}.webp', quality=82, method=6)
    print(i, c.size, full.size)
