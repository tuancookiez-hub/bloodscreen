# Contributing to Bloodscreen

Bug reports, ideas and pull requests are welcome, also small ones such as a typo.

## Report a bug

[Open an issue](https://github.com/tuancookiez-hub/bloodscreen/issues) with what you did, what you expected and what happened instead. Please add:

- the version of Bloodscreen and of Windows
- your graphics card, and whether you used a microphone or a webcam
- for a wrong film: what `ffprobe` says about it, or the film itself if nothing in it is private

Take passwords, keys and private things out of logs and screenshots first.

Found a security hole? Not in an issue, please: see [SECURITY.md](SECURITY.md).

## Before a big change

Open an issue first, so that we agree on it before you spend your time. Small fixes can come straight as a pull request.

**Good places to help:** real microphones and webcams, and graphics cards other than NVIDIA's. The README lists [what is not done yet](README.md#not-done-yet).

## Build it

You need Windows 11, Blood, LLVM 21 and the Visual Studio 2022 build tools. The README names the [version of Blood](README.md#build-it).

To make the finished program you also need Python with Pillow and numpy, and OpenScreen's pointers, which are not in this repository.

```powershell
$env:BLOOD_BIN = "C:\path\to\blood\bin"
$env:LLVM_HOME = "C:\path\to\llvm"
powershell -ExecutionPolicy Bypass -File b.ps1 check    # names and types, in seconds
powershell -ExecutionPolicy Bypass -File b.ps1 test     # all tests

git clone --depth 1 --branch v1.5.0 https://github.com/siddharthvaddem/openscreen ../openscreen
python tools/make_assets.py ../openscreen
powershell -ExecutionPolicy Bypass -File b.ps1 dist     # dist\Bloodscreen\Bloodscreen.exe
```

## Where things are

| | |
|---|---|
| `src/film` | everything about films: recording, drawing, the project file, export, captions |
| `src/shot` | screenshots |
| `src/ui` | the window: the recording bar, the editor, the settings |
| `src/windows` | the functions of Windows |
| `tests` | tests of the arithmetic, project files and captions |
| `tools` | Python scripts that prepare pictures, translations and the speech model |

The README says [more about each](README.md#how-it-is-built).

## Rules

- **Everything that runs is Blood.** Python and PowerShell only build it.
- **Nothing goes online by itself.** It fetches something only when the user asks for it.
- **The window and the export draw with the same code,** so that a film looks as it did in the editor.
- `src/windows/names.blood` and `src/film/themes.blood` are made by scripts in `tools`. Do not edit them by hand.
- No pictures of characters or brands that belong to others.

## Before you send it

- [ ] `b.ps1 test` passes.
- [ ] You recorded something short, exported it, and watched the film.
- [ ] The pull request does one thing, and says what changed, why, and how you tried it.

By contributing, you agree that your work is shared under this project's licence, the [MIT License](LICENSE).
