"""Puts the shared files and those of one system together: python tools/assemble.py linux
Blood then builds build/linux. Windows needs none of this: there `src` is the whole program."""
import pathlib, re, shutil, sys

root = pathlib.Path(__file__).resolve().parent.parent
system = sys.argv[1]
SHARED = """command.blood film/box.blood film/camera.blood film/cutter.blood film/export.blood film/project.blood film/scene.blood
film/session.blood film/themes.blood film/trail.blood ui/conf.blood ui/parts.blood ui/run.blood ui/editor.blood ui/side.blood ui/timeline.blood film/speech.blood""".split()
LIBS = {"linux": ["cairo", "pango-1.0", "pangocairo-1.0", "gio-2.0", "gobject-2.0", "glib-2.0", "fontconfig", "X11", "pulse-simple", "m"]}

to = root / "build" / system
shutil.rmtree(to, ignore_errors=True)
for name in SHARED:
    (to / name).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(root / "src" / name, to / name)
for file in (root / system).glob("*.blood"):
    shutil.copyfile(file, to / file.name)
names = set()
for file in to.rglob("*.blood"):
    names |= set(re.findall(r'^\s*priv fn .*= "(\w+)";$', file.read_text("utf-8"), re.M))
    names |= set(re.findall(r'@c_symbol\("(\w+)"\)', file.read_text("utf-8")))
version = re.search(r'version: "([^"]+)"', (root / "package.blood").read_text("utf-8")).group(1)
quoted = lambda list: ", ".join(f'"{n}"' for n in list)
(to / "package.blood").write_bytes(f"""Package {{
    name: "bloodscreen"
    version: "{version}"
    entry: "bloodscreen.main"
    ffi: Ffi {{
        symbols: [{quoted(sorted(names))}]
        {system}: Link {{ libs: [{quoted(LIBS[system])}] }}
    }}
}}
""".encode())
print(f"{to}: {len(names)} functions of the system")
