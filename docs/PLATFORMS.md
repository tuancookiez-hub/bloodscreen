# Bloodscreen on Linux and macOS

Rule for a tick: `[x]` only after it was seen working on that system, with where. `[~]` is built or only compiled. `[ ]` is open.

The owner's decision: build everything first and only compile it, without trials. Linux and macOS go out as a beta that says so and asks for bug reports, so `[~]` is enough
for them. Windows keeps its tests.

## How it is split

- `src` holds the program. What only works on Windows is in files of its own there.
- `linux` and `mac` each hold files that take the place of those Windows files, with the same functions inside. Each is a package of its own, so Windows never sees them.
- `tools/assemble.py linux|mac` puts the shared files and those of one system together in `build/SYSTEM`, and Blood builds that folder.
- Everything is written in Blood, as on Windows. Libraries of the system are called straight from it.

The same split is used by Bloodshot (one core, a host for each system) and by Blood's own `ui` package.

| Part | Windows | Linux | macOS |
|---|---|---|---|
| Drawing | Direct2D | Cairo and Pango | Core Graphics and Core Text |
| Reading and writing films | Media Foundation | FFmpeg, as a program beside it | AVFoundation |
| Recording the screen | Windows.Graphics.Capture | X11 first, then the desktop portal with PipeWire for Wayland | ScreenCaptureKit |
| Sound | WASAPI | PulseAudio, which PipeWire also answers | ScreenCaptureKit and AVAudioEngine |
| Windows, keys, pointer | Win32 | X11 (also runs under Wayland through XWayland) | AppKit |

## Order

1. Linux without a window: `still` and `export`.
2. Linux: the editor.
3. Linux: recording on X11, then Wayland.
4. macOS in the same order.
5. Screenshots and the sign in the tray on both.
6. Packages, README, release.

## Shared ground

- [x] Shared code apart from Windows code: the film engine and the editor
- [x] Windows still checks, passes its 27 tests and builds after the split (owner's PC)
- [x] `tools/assemble.py` (builds in Docker)

## Linux

- [~] Files, time and the board they share (Docker). Starting other copies of the program is only compiled
- [x] Drawing: shapes, pictures, text, shadows and blur (Docker, compared with Windows)
- [x] Reading films (Docker, MP4 with H.264)
- [x] Writing films with sound, and GIF (Docker)
- [x] `still` and `export` give the same picture as Windows: 97 to 99 % alike, other fonts apart
- [ ] Export is quick enough: 55 s for a restless film of 7.5 s (151 s at first), Windows needs 3.4 s. Cairo draws on one core; next is to share the film out over all cores
- [~] Signs on the buttons: Microsoft's Fluent icons (MIT), cut down to 70 by `tools/signs.py`
- [~] The editor: window, mouse, keys, clipboard, file dialogs (Zenity or KDialog). Missing: files dropped on the window
- [~] Sound while playing
- [ ] Recording the screen, a window, sound, microphone and webcam on X11
- [ ] Recording on Wayland
- [ ] The path of the pointer, for automatic zooms
- [ ] Screenshots
- [~] Captions, with the speech model fetched by curl
- [ ] arm64, as asked for in issue #3

## macOS

- [ ] Files, time, other copies of the program, the board they share
- [ ] Drawing
- [ ] Reading and writing films
- [ ] `still` and `export` give the same picture as Windows
- [ ] The editor
- [ ] Recording, with the permission macOS asks for
- [ ] The path of the pointer
- [ ] Screenshots
- [ ] Captions
- [ ] An app that opens: bundle, icon. Signing needs the owner's Apple account

## Where it is tried

- Linux x86-64: Docker on the owner's PC, with a virtual screen.
- Linux arm64 and macOS: GitHub's machines. Devin is out of credit.
- Not possible there: a real microphone, webcam and graphics card.
