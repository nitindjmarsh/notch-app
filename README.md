# Hexautil

A notch-style overlay for Windows, built with Python and PySide6.

It sits at the top-center of your screen, shows a live clock and CPU usage when collapsed, and expands on hover into a small hub.

## Status

Work in progress (Day 4 of a 14-day build).

### Working now
- Frameless, always-on-top notch with a custom-drawn shape
- Smooth hover expand/collapse animation
- Live clock and CPU usage with a chip icon on the collapsed bar
- Tab bar in the expanded view

### Planned
- Home, Music and System pages
- Now-playing display and controls (Windows media session)
- Animated sound bars
- System info tab
- Clipboard history
- Volume and brightness sliders
- Bluetooth toggle

See [PLAN.md](PLAN.md) for the full day-by-day plan.

## Run it

Requires Python 3.10+ on Windows.

```
pip install -r requirements.txt
python main.py
```

Double-click the notch to quit.

## Built with

- Python
- PySide6 (Qt)
- psutil
