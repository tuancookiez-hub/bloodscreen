"""Prepares the pictures from an OpenScreen checkout: python tools/make_assets.py PATH_TO_OPENSCREEN. A tool for the developer only."""
import os, re, shutil, subprocess, sys
from PIL import Image
SRC = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'assets'); TMP = os.path.join(HERE, 'tmp')
for d in ('wallpapers', 'thumbs', 'cursors/default'): os.makedirs(os.path.join(OUT, d), exist_ok=True)
os.makedirs(TMP, exist_ok=True)
for i in range(1, 19):
    p = Image.open(os.path.join(SRC, 'public', 'wallpapers', f'wallpaper{i}.jpg')).convert('RGB')
    b = p.copy(); b.thumbnail((3840, 3840), Image.Resampling.LANCZOS); b.save(os.path.join(OUT, 'wallpapers', f'wallpaper{i}.jpg'), quality=90)
    p.thumbnail((240, 240), Image.Resampling.LANCZOS); p.save(os.path.join(OUT, 'thumbs', f'wallpaper{i}.jpg'), quality=88)
# The pointers are drawings; a browser turns them into pictures eight times as large.
ts = open(os.path.join(SRC, 'src', 'lib', 'cursor', 'nativeCursor.ts'), encoding='utf8').read()
files = dict(re.findall(r'import (\w+Url) from "@/assets/cursors/([^"]+)"', ts))
block = ts[ts.index('const PRETTY_NATIVE_CURSOR_ASSETS'):ts.index('const TELEMETRY_CURSOR_ASSET')]
arts = re.findall(r'"?([\w-]+)"?: \{\s*imageDataUrl: (\w+),\s*width: ([\d.]+),\s*height: ([\d.]+),\s*hotspotX: ([\d.]+),\s*hotspotY: ([\d.]+)', block)
edge = next(p for p in (r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe') if os.path.exists(p))
lines = []
for kind, url, w, h, hx, hy in arts:
    svg = open(os.path.join(SRC, 'src', 'assets', 'cursors', files[url]), encoding='utf8').read()
    W, H = int(float(w) * 8), int(float(h) * 8)
    svg = re.sub(r'<svg ([^>]*)>', lambda m: '<svg ' + re.sub(r'\b(width|height)="[^"]*"', '', m[1]) + f' width="{W}" height="{H}" preserveAspectRatio="none">', svg, count=1)
    page = os.path.join(TMP, 'c.html'); open(page, 'w', encoding='utf8').write(f'<body style="margin:0;background:transparent">{svg}')
    out = os.path.abspath(os.path.join(OUT, 'cursors', 'default', kind + '.png'))
    subprocess.run([edge, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--default-background-color=00000000', f'--user-data-dir={os.path.join(TMP, "edge")}', f'--window-size={max(W, 600)},{max(H, 600)}', f'--screenshot={out}', 'file:///' + page.replace('\\', '/')], capture_output=True, timeout=60)
    Image.open(out).convert('RGBA').crop((0, 0, W, H)).save(out)
    lines.append(f'    ("default", "{kind}", {float(w)}, {float(h)}, {float(hx)}, {float(hy)})')
themes = open(os.path.join(SRC, 'src', 'lib', 'cursor', 'cursorThemes.ts'), encoding='utf8').read()
names = []
for t in re.split(r'\n\t\{', themes)[1:]:
    m = re.search(r'id: "([^"]+)",\s*name: "([^"]+)"', t)
    if not m: continue
    names.append(f'    ("{m[1]}", "{m[2]}")')
    for kind, path, w, h, hx, hy in re.findall(r'"?([\w-]+)"?: \{\s*assetPath: "([^"]+)",\s*width: ([\d.]+),\s*height: ([\d.]+),\s*hotspotX: ([\d.]+),\s*hotspotY: ([\d.]+)', t):
        d = os.path.join(OUT, 'cursors', m[1]); os.makedirs(d, exist_ok=True); shutil.copy(os.path.join(SRC, 'public', path), os.path.join(d, kind + '.png'))
        lines.append(f'    ("{m[1]}", "{kind}", {float(w)}, {float(h)}, {float(hx)}, {float(hy)})')
lines[0] = re.sub(r'([\d.]+)', lambda m: m[1], lines[0])
first = re.sub(r', ([\d.]+), ([\d.]+), ([\d.]+), ([\d.]+)\)', r', \1f64, \2f64, \3f64, \4f64)', lines[0])
open(os.path.join(HERE, '..', 'src', 'film', 'themes.blood'), 'w', encoding='utf8', newline='\n').write(
    '/// The pointers that can be chosen. Made by tools/make_assets.py from OpenScreen.\nnamespace bloodscreen\n\n/// Theme, kind, width, height and the point that points.\n'
    f'priv const POINTERS: [(str, str, f64, f64, f64, f64); {len(lines)}] = [\n' + ',\n'.join([first] + lines[1:]) + f'\n]\npriv const THEMES: [(str, str); {len(names)}] = [\n' + ',\n'.join(names) + '\n]\n')
print(len(arts), 'pointers', len(names), 'themes')
