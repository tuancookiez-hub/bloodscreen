"""Draws assets/bloodscreen.ico: a drop with a recording ring. Needs Pillow."""
import math, os
from PIL import Image, ImageDraw
S = 1024; out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'bloodscreen.ico')
im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im)
cx, cy, r = 512, 640, 330
a = math.acos(r / (cy - 40)); left = [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in [(-math.pi / 2 + a) + i * (2 * math.pi - 2 * a) / 200 for i in range(201)]]
d.polygon([(cx, 40)] + left, fill=(193, 18, 31, 255))
d.ellipse((cx - 190, cy - 190, cx + 190, cy + 190), outline=(255, 244, 240, 255), width=52); d.ellipse((cx - 88, cy - 88, cx + 88, cy + 88), fill=(255, 244, 240, 255))
im.resize((256, 256), Image.LANCZOS).save(out, sizes=[(n, n) for n in (16, 20, 24, 32, 40, 48, 64, 128, 256)])
