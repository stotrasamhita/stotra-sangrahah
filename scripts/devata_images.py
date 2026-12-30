#!/usr/bin/env python3
"""The line drawings of devata-images/ made ready for the books.

    python3 scripts/devata_images.py            # all of them; or name some: ganesha krishna

Each drawing is a large PNG on mottled paper. The paper is evened out, the drawing is cut to its own outline, and two small
files are written: devata-images/cream/ (charcoal ink on cream, for the screen) and devata-images/white/ (on white, for
print and Kindle). devata.sty uses these. The originals are not changed; RETOUCH below lists the one that needs a correction. Needs numpy and Pillow.
"""
import glob, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'devata-images')
INK, CREAM, WHITE = (0x36, 0x33, 0x2E), (0xFD, 0xEE, 0xD3), (255, 255, 255)
HEIGHT, SHADES, EDGE = 1500, 16, 24     # pixels, colours, margin left round the drawing


def without_third_foot(im):
    """adi-shankara.png has three feet: the one at the lower right is covered with the fur beside it."""
    foot = [(1090, 1681), (1110, 1672), (1138, 1661), (1160, 1649), (1183, 1631), (1190, 1628), (1210, 1628), (1222, 1627), (1236, 1634), (1245, 1645), (1247, 1660), (1244, 1678), (1231, 1693), (1214, 1705),
            (1194, 1705), (1174, 1701), (1158, 1692), (1140, 1686), (1100, 1682)]
    mask = Image.new('L', im.size)
    ImageDraw.Draw(mask).polygon(foot, fill=255)
    fur = im.copy()
    fur.paste(im.crop((1250, 1620, 1335, 1710)), (1165, 1620))
    fur.paste(im.crop((1240, 1600, 1320, 1690)), (1085, 1620))
    return Image.composite(fur, im, mask.filter(ImageFilter.GaussianBlur(1)))


RETOUCH = {'adi-shankara': without_third_foot}


def ink(path):
    """How much ink there is at each point, 0 (paper) to 1."""
    im = Image.open(path).convert('L')
    im = RETOUCH.get(os.path.basename(path)[:-4], lambda x: x)(im)
    small = im.resize((im.width // 8, im.height // 8), Image.BILINEAR)
    paper = small.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(12)).resize(im.size, Image.BICUBIC)
    a = np.asarray(im, float) / np.maximum(np.asarray(paper, float), 1)
    return np.clip((0.93 - a) / (0.93 - 0.32), 0, 1)


def crop(k):
    """Cut to the drawing, the same distance left and right of the middle of the sheet."""
    m = np.asarray(Image.fromarray(((k > .35) * 255).astype('uint8')).filter(ImageFilter.MedianFilter(3))) > 0
    ys, xs = np.where(m.sum(1) > 2)[0], np.where(m.sum(0) > 2)[0]
    h, w = k.shape
    half = min(max(w // 2 - xs[0], xs[-1] - w // 2) + EDGE, w // 2)
    return k[max(ys[0] - EDGE, 0):ys[-1] + EDGE, w // 2 - half:w // 2 + half]


def main(names):
    for f in sorted(glob.glob(os.path.join(D, '*.png'))):
        n = os.path.basename(f)
        if names and n[:-4] not in names:
            continue
        k = Image.fromarray((crop(ink(f)) * 255).astype('uint8'))
        k = k.resize((round(k.width * HEIGHT / k.height), HEIGHT), Image.LANCZOS)
        q = np.rint(np.asarray(k, float) / 255 * (SHADES - 1)).astype('uint8')
        q[q < 2] = 0                    # specks of the paper
        for name, paper in (('cream', CREAM), ('white', WHITE)):
            out = Image.fromarray(q, 'P')
            out.putpalette([round(p + (i - p) * s / (SHADES - 1)) for s in range(SHADES) for p, i in zip(paper, INK)])
            os.makedirs(os.path.join(D, name), exist_ok=True)
            out.save(os.path.join(D, name, n), optimize=True, bits=4)
        print(n, k.size, os.path.getsize(os.path.join(D, 'cream', n)) // 1024, 'KB')


if __name__ == '__main__':
    main(sys.argv[1:])
