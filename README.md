<h1 align="center">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/banner.png">
  <img src="docs/assets/banner.webp" width="100%" alt="Bloodscreen: a screen recorder and editor for Windows 11 and 10, written in Blood. A sheet of blood parts to black as the name is written into it.">
</picture>
</h1>

<p align="center">
  <a href="https://github.com/tuancookiez-hub/bloodscreen/blob/main/LICENSE"><img src="https://img.shields.io/github/license/tuancookiez-hub/bloodscreen?style=flat-square&color=8B0000" alt="MIT License"></a>
  <a href="https://blood-lang.org"><img src="https://img.shields.io/badge/written%20in-Blood-8B0000?style=flat-square" alt="Written in Blood"></a>
  <a href="https://github.com/tuancookiez-hub/bloodscreen/releases/latest"><img src="https://img.shields.io/badge/platform-Windows%2011%20%7C%2010-0078D4?style=flat-square&logo=windows&logoColor=white" alt="Windows 11 and 10"></a>
  <a href="https://github.com/tuancookiez-hub/bloodscreen/releases/latest"><img src="https://img.shields.io/github/v/release/tuancookiez-hub/bloodscreen?style=flat-square&color=8B0000" alt="Latest release"></a>
  <a href="https://github.com/tuancookiez-hub/bloodscreen/commits/main"><img src="https://img.shields.io/github/last-commit/tuancookiez-hub/bloodscreen?style=flat-square" alt="Last commit"></a>
</p>

**Bloodscreen records your screen and turns it into a demo video, and takes screenshots you can draw on.** It zooms in where your pointer rests, writes captions on
your own PC, and exports MP4 or GIF.
It is [OpenScreen](https://github.com/siddharthvaddem/openscreen) rewritten in [Blood](https://blood-lang.org): one program of 1.9 MB that talks straight to Windows,
with no Electron, no ffmpeg and no C.

**[Download Bloodscreen.zip](https://github.com/tuancookiez-hub/bloodscreen/releases/latest/download/Bloodscreen.zip)** (4 MB, Windows 11, or Windows 10 from version 2004). Unpack it anywhere, keep its files together, and start `Bloodscreen.exe`.

**Windows may warn you** about an unknown publisher, because the program is not signed: *More info*, then *Run anyway*. The checksum of the file is on the
[release page](https://github.com/tuancookiez-hub/bloodscreen/releases/latest).

Version 0.2.4. It was made on one PC with an NVIDIA card, so [some things are untried](#not-done-yet). An independent project, not affiliated with
OpenScreen or the Blood team.

[What it does](#what-it-does) · [How it is built](#how-it-is-built) · [Numbers](#numbers) · [Build it](#build-it) · [Not done yet](#not-done-yet) · [Credits](#credits)

<h2 id="what-it-does"><img src="docs/assets/does.webp" width="100%" alt="What it does"></h2>

<img src="docs/assets/editor.webp" width="100%" alt="The editor: the recording with a caption on it, the time line below, and the settings with the Glass and Blood themes on the right.">

- **Records** a screen or a window at 60 pictures a second, with the PC's sound. Countdown, pause, restart, and a sign beside the clock that turns red.
- **Zooms by itself** where the pointer rested. It picked the same moments as OpenScreen on the six recordings that were compared.
  Want a plain recording? Press *Auto zoom: on* above the time line. It stays off for the next ones too, until you press it again.
- **Writes captions** with Whisper, on the processor. Nothing is uploaded. The first time it downloads the speech model, 41 MB, and keeps it.
- **Cuts to the frame.** Each cut is a red piece on a line of its own, below a strip of the film's pictures. While you drag an end, the preview shows the frame that stays
  beside it. Hold `Shift` for ten times finer.
- **Edits:** speed, crop, blur, notes, pictures, keyframes, backgrounds, a larger and smoother pointer, and rings where you clicked. The preview zooms in for exact work.
- **Keeps what it recorded.** The film is written in finished pieces, so it still opens when the program is killed. Only the pointer's track is lost then. When a recording breaks off, what there is stays.
- **Notices lost sound.** When a microphone or the speakers are unplugged, it warns you, goes on, and takes the device again once it is back. It follows when you
  change to a headset.
- **Long films stay light:** sound is read bit by bit. A film of one hour takes about 180 MB in the editor.
- **Opens `.openscreen` projects** and saves them. OpenScreen opens them again, but sets free zoom amounts to its own six steps.
- **Goes where you put it.** Drag the bar by its dots to any place on any screen. It settles in the middle when it is almost there, and stays anywhere else. It comes in two sizes: with names, or compact with signs only.
- **Two looks:** Glass, as it comes, and Blood.

<img src="docs/assets/draw.webp" width="100%" alt="The drawing window: a screenshot with a red arrow and frame on it, and two numbers hidden under a mosaic.">

- **Takes screenshots.** Press `Ctrl+PrtSc`, or a shortcut of your own. The screen freezes, and you choose an area, a window, a whole screen or a free shape. The picture is
  copied and saved at once.
- **Draws on them** in twelve sizes: pen, highlighter, lines, arrows, shapes, words, crop, and a mosaic or blur to paint over what is private. What you draw goes to the clipboard by itself, so pasting gives the marked picture. The saved screenshot stays as it was; `Ctrl+S` saves the marked one beside it.
- **Reads the text in a picture,** with Windows on your PC. Select words to copy them, copy all, or hide the emails and phone numbers it finds. Look over the result: it can miss some.
- **Goes on from there:** put emoji on it, share it, open the folder, save somewhere else, open it in Paint, or print. The screenshots folder can be changed.
- **Keeps one window.** The next screenshot takes the place of the last one
  in the same window. It asks first when a drawing is not saved.
- **Can take over `PrtSc`.** That is a switch behind the gear on the bar, off at first. Windows' own switch for Snipping Tool is then off for as long as Bloodscreen waits, and is put
  back afterwards. It holds back no other key and notes none.
- **Stays beside the clock when closed,** ready for the keys and without the graphics card. *Quit* there ends all of it. A switch in the settings makes closing the end of it at once.

| Keys | |
|---|---|
| `Space` | play |
| `Z` `T` `S` `A` `B` | add a zoom, a cut, a speed, a note, a blur |
| `[` `]` | begin or end the chosen cut at the playhead |
| `Left` `Right` | one frame back or on |
| `Del`, `Ctrl+E` | delete, export |
| `Ctrl+wheel` | closer, in the preview and on a screenshot |
| `Alt+wheel`, `Alt` and drag | sideways, and in any direction |
| `Ctrl+Shift+F9` | stop a recording from anywhere |

The letters, `Space` and the screenshot key can be changed.

<h2 id="how-it-is-built"><img src="docs/assets/built.webp" width="100%" alt="How it is built"></h2>

Everything that runs is Blood. The Python and PowerShell files only build it.

| Part | What Windows does | What Blood does |
|---|---|---|
| Recording | Windows.Graphics.Capture, WASAPI | takes the pictures and the sound, follows the pointer |
| Films | Media Foundation, on the graphics card | reads and writes MP4 in safe pieces, writes GIF |
| Drawing | Direct2D and Direct3D 11 | every moment of the film, the same for window and export |
| Captions | nothing | all of Whisper tiny, in `src/film/speech.blood` |

Recording and exporting are programs of their own, so the window can go without taking them along.

| Folder | What |
|---|---|
| `src/main.blood`, `src/seal.blood` | the commands; putting the icon into the program |
| `src/windows` | Windows' functions (`os`) and the numbers of its objects' methods (`names`, made by a tool) |
| `src/film` | everything about films: drawing (`card`), reading and writing (`film`), the project file (`project`), zooms, pointer and cuts (`camera`), one moment of the film (`scene`, `session`), `record`, `export`, `player`, sound in pieces (`sound`), captions (`speech`) and the pointers (`themes`, made by a tool) |
| `src/shot` | screenshots: waiting beside the clock (`tray`), choosing (`snap`), the preview and drawing on it (`shown`) |
| `src/ui` | the window: `app` runs it, `ui` has the buttons and the look, then the recording bar (`bar`), the editor (`editor`, `timeline`, `side`) and the settings (`conf`) |
| `tests` | tests of the arithmetic, project files and captions |
| `tools` | Python scripts that prepare pictures, translations and the speech model |
| `assets` | what belongs beside the program |

It fetches two things from the internet, and only when you ask for them: the speech model with your first captions, and a Google font when you add one.

### Linux and macOS

**An untested beta.** It compiles for Linux (x86-64 and arm64) and for Macs with Apple silicon, and that is all that is known about most of it. Only the film engine was run on Linux, where
an early version drew and exported the same film as Windows. The window, recording and everything on the Mac have never been started by anyone. Please try it on something
unimportant, and [report what breaks](https://github.com/tuancookiez-hub/bloodscreen/issues).

| | Linux | macOS 15 or newer |
|---|---|---|
| Needs | FFmpeg, Cairo, Pango, PulseAudio or PipeWire, and Zenity or KDialog | `brew install ffmpeg cairo pango fontconfig` |
| Records | screen, window, the computer's sound, microphone, webcam | a screen, microphone, webcam |
| Wayland | also GStreamer with PipeWire, and the desktop's portal | |
| Missing | screenshots, the sign beside the clock | the same, the computer's sound, single windows |

Their own code is in `unix` (what both share), `linux` and `mac`. `sh tools/pack.sh linux NAME.tar.gz` or `sh tools/pack.sh mac NAME.zip` builds them with Blood 0.0.28. **[Download the beta](https://github.com/tuancookiez-hub/bloodscreen/releases/tag/linux-mac-beta-1)**. What is done and
what is not: [docs/PLATFORMS.md](docs/PLATFORMS.md).

<h2 id="numbers"><img src="docs/assets/numbers.webp" width="100%" alt="Numbers"></h2>

<img src="docs/assets/obs.webp" width="100%" alt="Recording the same window. OBS 33.0.3: 617 MB on disk, 173 MB of memory, 18% processor. Bloodscreen: 56 MB, 58 MB, 7.8%.">

**Early numbers.** Measured on 25 and 26 December 2026 with version 0.1.0, on one busy PC and with few runs. They show the direction, not the last digit. Only the size on disk
is that of 0.2.0; the picture above still has the old one.

| | Bloodscreen | OpenScreen 1.5.0 | OBS 33.0.3 |
|---|---|---|---|
| Size on disk | **5 MB**, 46 MB with captions | 1,024 MB | 617 MB |
| Memory, recording | **58 MB** | 326 MB | 173 MB |
| Processor, recording | **7.8%** | 64% | 18% |
| Memory, editor open | **87 MB** | 334 MB | no editor |
| Processor, editor open and idle | **0.3%** | 38% | no editor |
| Export of 34 s in 1080p | **9.6 to 15 s** | 36 s | no editor |
| Size of that film | 87 MB | **77 MB** | no editor |

Middle values of one to four runs; OBS and OpenScreen's recording and export ran once. Processor is the share of one core. Memory is what belongs to the program alone, all
its processes together. All recorded the same window at 60 pictures a second. OpenScreen's idle load comes with a 180 Hz screen, as its editor redraws all the time;
expect less at 60 Hz. OBS also drew its preview and wrote a sound track.

**OBS does far more:** streaming, scenes, sources, plugins. Bloodscreen takes its place only for recording a screen or a window.

<h2 id="build-it"><img src="docs/assets/build.webp" width="100%" alt="Build it"></h2>

To use it you only need the [download](https://github.com/tuancookiez-hub/bloodscreen/releases/latest). To build it: Windows 11, Blood 0.0.28, LLVM 21, the Visual Studio 2022 build tools, and
Python with Pillow and numpy.

```powershell
git clone https://github.com/tuancookiez-hub/bloodscreen
git clone --depth 1 --branch v1.5.0 https://github.com/siddharthvaddem/openscreen
cd bloodscreen
python tools/make_assets.py ../openscreen      # its wallpapers and pointers, which are not in here

$env:BLOOD_BIN = "C:\path\to\blood\bin"
$env:LLVM_HOME = "C:\path\to\llvm"
powershell -ExecutionPolicy Bypass -File b.ps1 test
powershell -ExecutionPolicy Bypass -File b.ps1 dist     # dist\Bloodscreen, and the same as a zip
```

Recordings go to `Videos/Bloodscreen`, settings to `%APPDATA%/bloodscreen`. Without a window: `Bloodscreen.exe export FILE OUT.mp4`,
`Bloodscreen.exe still FILE MS WIDTH OUT.png`. The download has backgrounds of its own and the plain pointers; OpenScreen's others can be added with `make_assets.py`.

<h2 id="not-done-yet"><img src="docs/assets/not-yet.webp" width="100%" alt="Not done yet"></h2>

- [ ] **Microphone and webcam:** written, never tried with a real one. Make a short test first.
- [ ] **Other graphics cards** than the NVIDIA one it was written on.
- [ ] **Windows 10 itself.** The program was tried on Windows Server 2022, which is close to it and has the same older fonts. Windows 10 shows a yellow frame around what is recorded.
- [ ] **An updater.** New versions are on the [releases page](https://github.com/tuancookiez-hub/bloodscreen/releases).
- [ ] **All texts in 12 other languages:** what OpenScreen has no translation for stays English.
- [ ] **Linux and macOS:** a [beta](#linux-and-macos) that nobody has tried yet.

Tried: recordings and exports of ten minutes, the latter in 2560x1440. Films made by ffmpeg can end up with the picture up to 30 ms behind the sound.

<h2 id="credits"><img src="docs/assets/credits.webp" width="100%" alt="Credits"></h2>

After [OpenScreen](https://github.com/siddharthvaddem/openscreen) by Siddharth Vaddem: the idea, the behaviour and the project file are his. Captions use Whisper by OpenAI.

## Contributing

Bug reports, ideas and pull requests are welcome: [CONTRIBUTING.md](CONTRIBUTING.md) says how to build it and what to look out for. Found a security hole? Please tell it
[in private](SECURITY.md).

## Licence

Copyright (c) 2026 [tuancookiez-hub](https://github.com/tuancookiez-hub). Bloodscreen is open source under the [MIT License](LICENSE): use it, change it and sell it, also in closed programs. What comes from others keeps its own licence: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

**Say where it comes from.** The licence asks you to keep the copyright notice in every copy, also when you take only a larger part of the code. A link to
[Bloodscreen](https://github.com/tuancookiez-hub/bloodscreen) where your users can see it is not required, but very welcome.

## Support

<a href="https://ko-fi.com/tuandev"><img src="https://raw.githubusercontent.com/tuancookiez-hub/.github/main/assets/kofi.png" width="640" alt="Buy me a coffee: scan the code or click to open ko-fi.com/tuandev"></a>
