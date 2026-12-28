"""Draws assets/fist.cur: the closed hand one carries the bar with. Needs Pillow."""
import os, struct
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fist.cur')
K = 32                                        # points for each unit; the hand lies in a field of 32 by 32 units
BLACK, WHITE = (17, 17, 17, 255), (255, 255, 255, 255)


def draw(n):
    """The hand `n` pixels wide. Its line is at least one pixel thick, so that it stays clear when small."""
    line = max(1.25, 32 / n * 1.1)
    hand = Image.new('L', (32 * K, 32 * K)); d = ImageDraw.Draw(hand)
    r = lambda x, y, x2, y2, c: d.rounded_rectangle([v * K for v in (x, y, x2, y2)], c * K, fill=255)
    for x, top in ((8.2, 9.6), (12.3, 8.6), (16.4, 8.9), (20.4, 10.2)): r(x, top, x + 4.6, 19, 2.2)   # fingers bent in
    r(5.6, 13.6, 12.5, 20.2, 2.8)                                                                     # thumb
    r(8.2, 13, 25, 23.2, 4.2); r(10.2, 18, 23.2, 26, 2.6)                                             # palm and wrist
    e = round(line * K); wide = Image.new('L', hand.size); w = ImageDraw.Draw(wide)
    edge = hand.filter(ImageFilter.FIND_EDGES).load()
    for y in range(0, 32 * K, 4):
        for x in range(32 * K):
            if edge[x, y]: w.ellipse((x - e, y - e, x + e, y + e), fill=255)
    for x in range(0, 32 * K, 4):
        for y in range(32 * K):
            if edge[x, y]: w.ellipse((x - e, y - e, x + e, y + e), fill=255)
    im = Image.new('RGBA', hand.size); im.paste(BLACK, (0, 0), wide); im.paste(WHITE, (0, 0), hand)
    d = ImageDraw.Draw(im)
    for x, y in ((12.55, 12.2), (16.65, 11.8), (20.7, 12.4)): d.line([x * K, y * K, x * K, 16.4 * K], fill=BLACK, width=round(line * 0.85 * K))
    d.line([(8.4 * K, 17.2 * K), (11.2 * K, 17.2 * K)], fill=BLACK, width=round(line * 0.7 * K))
    return im.resize((n, n), Image.LANCZOS)


def entry(im):
    """As Windows keeps it: blue, green, red and alpha from below, and a mask that nothing uses."""
    n = im.width; px = im.load()
    rows = b''.join(bytes((px[x, y][2], px[x, y][1], px[x, y][0], px[x, y][3])) for y in range(n - 1, -1, -1) for x in range(n))
    return struct.pack('<IiiHHIIiiII', 40, n, n * 2, 1, 32, 0, 0, 0, 0, 0, 0) + rows + bytes((n + 31) // 32 * 4 * n)


if __name__ == '__main__':
    sizes = (32, 40, 48, 64, 96); parts = [entry(draw(n)) for n in sizes]; at = 6 + 16 * len(sizes); head = struct.pack('<HHH', 0, 2, len(sizes))
    for n, p in zip(sizes, parts): head += struct.pack('<BBBBHHII', n, n, 0, 0, n // 2, n // 2, len(p), at); at += len(p)
    open(OUT, 'wb').write(head + b''.join(parts))
