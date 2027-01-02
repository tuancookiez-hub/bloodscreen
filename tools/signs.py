"""Makes assets/fonts/signs.ttf for Linux and macOS: Microsoft's Fluent System Icons (MIT) under the numbers that the program uses for Windows' own icons.
python tools/signs.py FOLDER, with Regular.ttf, Regular.json, Filled.ttf and Filled.json from github.com/microsoft/fluentui-system-icons/tree/main/fonts. Needs fontTools."""
import json, pathlib, sys
from fontTools import subset
from fontTools.ttLib import TTFont

SIGNS = {
    0xE70D: "chevron_down", 0xE70F: "edit", 0xE710: "add", 0xE711: "dismiss", 0xE712: "more_horizontal", 0xE713: "settings", 0xE714: "video", 0xE71A: "stop",
    0xE71F: "zoom_out", 0xE720: "mic", 0xE722: "camera", 0xE72A: "arrow_right", 0xE72C: "arrow_clockwise", 0xE72D: "share", 0xE737: "window", 0xE738: "subtract",
    0xE739: "square", 0xE749: "print", 0xE74D: "delete", 0xE74E: "save", 0xE74F: "speaker_mute", 0xE75C: "eraser", 0xE767: "speaker_2", 0xE768: "play",
    0xE769: "pause", 0xE76B: "chevron_left", 0xE76C: "chevron_right", 0xE76D: "pen", 0xE76E: "emoji", 0xE771: "paint_brush", 0xE790: "color", 0xE792: "save_edit",
    0xE7A6: "arrow_redo", 0xE7A7: "arrow_undo", 0xE7A8: "crop", 0xE7C1: "flag", 0xE7C8: "record", 0xE7E6: "highlight", 0xE7F0: "closed_caption", 0xE7F4: "desktop",
    0xE838: "folder_open", 0xE890: "eye", 0xE892: "previous", 0xE8A3: "zoom_in", 0xE8A7: "open", 0xE8B0: "cursor", 0xE8B7: "folder", 0xE8B8: "video_person",
    0xE8B9: "image", 0xE8BB: "dismiss", 0xE8C6: "cut", 0xE8C8: "copy", 0xE8D2: "text_font", 0xE8DB: "text_italic", 0xE8DC: "text_underline", 0xE8DD: "text_bold",
    0xE8E2: "text_align_right", 0xE8E3: "text_align_center", 0xE8E4: "text_align_left", 0xE916: "timer", 0xE921: "subtract", 0xE945: "flash", 0xE9A6: "zoom_fit",
    0xEA3A: "circle", 0xEB42: "drop", 0xEC4A: "top_speed", 0xED1A: "eye_off", 0xEDE1: "arrow_export", 0xEE56: "scan", 0xF781: "mic_off",
}
folder = pathlib.Path(sys.argv[1])
font, names = TTFont(folder / "Regular.ttf"), json.loads((folder / "Regular.json").read_text())
have = font.getBestCmap()
new, missing = {}, []
for code, name in SIGNS.items():
    at = next((names[f"ic_fluent_{name}_{n}_regular"] for n in (20, 24, 16) if f"ic_fluent_{name}_{n}_regular" in names), None)
    if at is None: missing.append(name)
    else: new[code] = have[at]
if missing: sys.exit(f"not in Fluent: {missing}")
for table in font["cmap"].tables: table.cmap = dict(new)
how = subset.Options(); how.layout_features = []; how.name_IDs = ["*"]; how.notdef_outline = True
cut = subset.Subsetter(how); cut.populate(unicodes=list(new)); cut.subset(font)
for n in font["name"].names:
    if n.nameID in (1, 3, 4, 16): n.string = "Bloodscreen Signs"
    if n.nameID == 6: n.string = "BloodscreenSigns"
to = pathlib.Path(__file__).resolve().parent.parent / "assets/fonts/signs.ttf"
to.parent.mkdir(parents=True, exist_ok=True)
font.save(to)
print(len(new), "signs,", to.stat().st_size, "bytes")
