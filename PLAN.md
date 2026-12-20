# Hexautil: 14-Day Build Plan

A notch-style overlay hub for Windows, built with Python and PySide6.
Goal: ship a working v1.0 on GitHub, strong enough for an ASDI application.

Daily routine: 3-4 hrs build, 1 DSA problem, 1 clear Git commit.

## Progress

| Day | Build | Done when | Status |
|---|---|---|---|
| 1 | Project setup, venv, first window, GitHub repo | Repo is live | Done |
| 2 | Frameless always-on-top notch at top-center | Notch on screen | Done |
| 3 | Hover expand/collapse with animation | Smooth open/close | Done |
| 4 | Collapsed status bar (clock, logo, CPU chip), tab navigation with `QStackedWidget` | Live bar, tabs switch pages | In progress (status bar done) |
| 5 | Read now-playing info with `winsdk` | Prints title and artist | |
| 6 | Music tab UI: art, title, artist, live updates | Changes with the song | |
| 7 | Play/pause/skip, progress bar | Controls work | |
| 8 | Animated sound bars (fake first) | Bars move only while playing | |
| 9 | System info tab (`psutil`) | Live CPU, RAM, battery | |
| 10 | Clipboard history tab, with clear and pause | Copied text shows up | |
| 11 | Volume slider (`pycaw`) | Slider changes system volume | |
| 12 | Brightness slider (`screen-brightness-control`) | Slider changes screen brightness | |
| 13 | Hide in fullscreen, settings file, package the .exe | Portable zip works | |
| 14 | README, demo GIF, GitHub Release v1.0, add to resume | Shipped | |

## My tuned settings

- `RADIUS = 20` (drawn with `r = min(self.RADIUS, h // 2)`)
- `COLLAPSED = (353, 33)`
- `EXPANDED = (650, 250)`
- Animation: 490 ms, `OutQuad`
- Collapsed bar: clock left, logo centre, CPU chip icon and percentage right

## After Day 14 (v2)

- Bluetooth on/off toggle and connected devices
- Real audio-reactive sound bars (WASAPI loopback + FFT with numpy)
- File shelf with drag and drop
- Calendar tab

## Rules

- Commit daily with a clear message, e.g. "Add hover expand animation".
- If a day slips, cut scope (clipboard, brightness) before cutting days.
- No v2 features before Day 14.
- Stuck for more than 1 hour: ask for help with the error and the code.
- Check that the file is complete and saved (`Ctrl+S`) before debugging.

## Known caveats

- Brightness works on laptop screens. External monitors depend on DDC/CI.
- Fullscreen apps can cover or be covered by the notch, so hide it in fullscreen.
- Clipboard history captures anything copied, including passwords. Keep clear and pause controls.
- Unsigned PyInstaller builds may trigger SmartScreen or antivirus warnings.

## Resume bullets to earn

- Built a Windows notch-style overlay in Python/PySide6 with animated, custom-painted UI.
- Integrated the Windows media session API for live playback info and controls.
- Packaged and released a portable build on GitHub.
