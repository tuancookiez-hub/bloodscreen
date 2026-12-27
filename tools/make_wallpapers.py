"""Draws the 18 backgrounds of the download: python tools/make_wallpapers.py FOLDER, which gets wallpapers and thumbs. Needs Pillow and numpy."""
import os, sys
import numpy as np
from PIL import Image
W, H = 2560, 1440
# Ground, then the colours of the lights over it.
LOOKS = ['120308 7d0a1c e11d38 ff6a3d', '0b1026 2a3fa8 7b5cff ff7ac6', '06231f 0f766e 5eead4 fef3c7', '1f0a2e 7e22ce f472b6 fdba74', '0a0a0a 3f0d16 9f1239 1c1917', 'f5efe6 f2c9a1 e58f7b 9fb8ad',
         '071a2f 0369a1 38bdf8 e0f2fe', '1a1205 92400e f59e0b fde68a', 'eef2ff a5b4fc f0abfc 99f6e4', '101010 334155 64748b cbd5e1', '0f1f12 166534 84cc16 fef9c3', '2b0a1f be185d fb7185 ffe4e6',
         'fff7ed fdba74 fb7185 c084fc', '020617 1e1b4b 4338ca 22d3ee', '1c0f0a 7c2d12 ea580c fef3c7', 'f8fafc cbd5e1 94a3b8 e2e8f0', '0c0a1d 581c87 db2777 f97316', '031716 134e4a dc2626 fb923c']
def color(text): return np.array([int(text[i:i + 2], 16) / 255 for i in (0, 2, 4)]) ** 2.2
out = sys.argv[1]
for folder in ('wallpapers', 'thumbs'): os.makedirs(os.path.join(out, folder), exist_ok=True)
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
x, y = x / H, y / H
for n, look in enumerate(LOOKS, 1):
    rng = np.random.default_rng(n * 7)
    ground, *lights = [color(c) for c in look.split()]
    # The plane is bent a little, so that the lights flow instead of being round.
    a, b, c, d = rng.uniform(0, 6.28, 4)
    u = x + 0.16 * np.sin(2.3 * y + a) + 0.07 * np.sin(4.1 * x + b)
    v = y + 0.16 * np.sin(1.9 * x + c) + 0.07 * np.sin(3.7 * y + d)
    picture = np.ones((H, W, 3), np.float32) * ground
    for i, light in enumerate(lights * 2):
        px, py, size = rng.uniform(0, W / H), rng.uniform(0, 1), rng.uniform(0.28, 0.6) * (1 if i < 3 else 0.6)
        share = np.exp(-((u - px) ** 2 + (v - py) ** 2) / (2 * size * size))[..., None] * (0.85 if i < 3 else 0.5)
        picture = picture * (1 - share) + light * share
    # A trace of grain, so that the slopes do not show steps.
    shown = np.clip(picture, 0, 1) ** (1 / 2.2) * 255 + rng.normal(0, 1.1, (H, W, 1))
    image = Image.fromarray(np.clip(shown, 0, 255).astype(np.uint8))
    image.save(os.path.join(out, 'wallpapers', f'wallpaper{n}.jpg'), quality=88)
    image.thumbnail((240, 240), Image.Resampling.LANCZOS)
    image.save(os.path.join(out, 'thumbs', f'wallpaper{n}.jpg'), quality=88)
