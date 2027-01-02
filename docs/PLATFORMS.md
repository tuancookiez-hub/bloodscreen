# Bloodscreen on Linux and macOS

Rule for a tick: `[x]` only after it was seen working on that system, with where. `[~]` is built or only compiled. `[ ]` is open.

The owner's decision: build everything first and only compile it, without trials. Linux and macOS go out as a beta that says so and asks for bug reports, so `[~]` is enough
for them. Windows keeps its tests.

## How it is split

- `src` holds the program. What only works on Windows is in files of its own there.
- `unix` (for both), `linux` and `mac` hold files that take the place of those Windows files, with the same functions inside. Each is a package of its own, so Windows never
  sees them.
- `tools/assemble.py linux|mac` puts the shared files and those of one system together in `build/SYSTEM`, and Blood builds that folder.
- Everything is written in Blood, as on Windows. Libraries of the system are called straight from it.

The same split is used by Bloodshot (one core, a host for each system) and by Blood's own `ui` package.

| Part | Windows | Linux | macOS |
|---|---|---|---|
| Drawing | Direct2D | Cairo and Pango | Cairo and Pango |
| Reading and writing films | Media Foundation | FFmpeg, as a program beside it | the same |
| Recording the screen | Windows.Graphics.Capture | FFmpeg on X11; the desktop portal and GStreamer with PipeWire on Wayland | FFmpeg through AVFoundation |
| Sound while playing | WASAPI | PulseAudio, which PipeWire also answers | AudioQueue |
| Windows, keys, pointer | Win32 | X11 (also runs under Wayland through XWayland) | AppKit |

What Linux and macOS have in common is in `unix`. ScreenCaptureKit would give the Mac single windows and the computer's sound; that is the next step there.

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
- [~] Export with several copies of the program, each a piece of the film. On one core a restless film of 7.5 s took 55 s, Windows 3.4 s. The gain is not measured
- [~] Signs on the buttons: Microsoft's Fluent icons (MIT), cut down to 70 by `tools/signs.py`
- [~] The editor: window, mouse, keys, clipboard, file dialogs (Zenity or KDialog). Missing: files dropped on the window
- [~] Sound while playing
- [~] Recording the screen, a window, sound, microphone and webcam on X11
- [~] Recording on Wayland, with the pointer in the picture
- [~] The path of the pointer, for automatic zooms (X11 only)
- [ ] Screenshots
- [~] Captions, with the speech model fetched by curl
- [~] arm64, as asked for in issue #3

## macOS

- [~] Files, time, other copies of the program, the board they share
- [~] Drawing
- [~] Reading and writing films
- [ ] `still` and `export` give the same picture as Windows
- [~] The editor
- [~] Recording a screen, microphone and webcam
- [ ] Recording single windows and the computer's sound
- [~] The path of the pointer
- [ ] Screenshots
- [~] Captions
- [~] An app: bundle, without an icon. Signing needs the owner's Apple account

## Where it was compiled

- Linux x86-64: Docker on the owner's PC, where the first film engine was also run. Linux x86-64, arm64 and macOS: GitHub's machines, `.github/workflows/build.yml`.
