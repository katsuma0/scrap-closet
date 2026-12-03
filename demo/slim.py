"""Slims an app backup for the web demo: drops the original photos, cut-out settings and prices, and
recompresses the stickers (WebP, at most 560 px) and the look pictures (JPEG).

    python3 demo/slim.py BACKUP.json demo/closet.json
"""
import base64
import io
import json
import sys

from PIL import Image


def webp(url, maxd=560, q=80):
    im = Image.open(io.BytesIO(base64.b64decode(url.split(',', 1)[1]))).convert('RGBA')
    s = min(1, maxd / max(im.size))
    if s < 1:
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    out = io.BytesIO()
    im.save(out, 'WEBP', quality=q, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(out.getvalue()).decode()


def jpeg(url, q=80):
    im = Image.open(io.BytesIO(base64.b64decode(url.split(',', 1)[1]))).convert('RGB')
    out = io.BytesIO()
    im.save(out, 'JPEG', quality=q, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(out.getvalue()).decode()


def main(src, dst):
    d = json.load(open(src))
    for it in d.get('items', []):
        for k in ('original', 'cut', 'price'):
            it.pop(k, None)
        for k in ('sticker', 'stickerDark'):
            if it.get(k):
                it[k] = webp(it[k])
    for o in d.get('outfits', []):
        if o.get('thumb'):
            o['thumb'] = jpeg(o['thumb'])
    d['demo'] = True
    with open(dst, 'w') as f:
        json.dump(d, f, separators=(',', ':'))
    print(f"{len(d.get('items', []))} items, {len(d.get('outfits', []))} looks -> {dst}")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
