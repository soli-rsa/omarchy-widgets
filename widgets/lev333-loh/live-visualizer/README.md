# Live Visualizer

Real-time 60 FPS 24-band audio spectrum visualizer for Omalauncher — with both **Hi-Fi** and **16-bit Pixel** render engines.

## What's in 2.0

- **Two render engines:** smooth 60 FPS **Hi-Fi** mode and an independent **16-bit Pixel** mode (with chunky pixel bars/segments/dots/wave/ribbon, CRT scanlines, pixel rack hardware, and retro `Press Start 2P` HUD & settings UI).
- **5 visualizer styles:** `Bars`, `LED`, `Dots`, `Wave`, and `Ribbon` — each with optional **Mirrored** up-and-down layout.
- **7 color palettes:** `Theme`, `Hi-Fi`, `VFD`, `Sunset`, `Cyber`, `Spectrum` (full rainbow), and `Mono`.
- **4 backdrops / frames:** `Theme`, `OLED`, `Rack` (studio rack-mount chassis with screws and status LED), and frosted `Glass`.
- **6 one-tap presets + persistent Custom:** `Theme`, `Hi-Fi 80s`, `VFD Studio`, `Cyber Neon`, `Sunset`, and `Spectrum` (presets preserve your chosen Hi-Fi / Pixel engine).
- **Signal & HUD controls:** `Peak hold` with studio decay, `Response` (`Snappy` / `Balanced` / `Smooth`), `Gain` (`0.7×`–`1.6×`), `dB grid`, `Track HUD`, and optional fallback wave when the bridge is off.
- **4 languages:** `en`, `ru`, `uk`, and `zh`.

## How it works

Because Android does not expose raw PCM audio streams through `NotificationListenerService`, this widget pairs with the open-source companion app **[VisBridge](https://github.com/lev333-loh/vis-bridge)** running locally on the phone:

- **VisBridge** captures FFT spectrum metadata (`Visualizer(0)` or `AudioPlaybackCapture` fallback) and broadcasts 24 normalized frequency bands (`[0.0..1.0]`) over `ws://127.0.0.1:18765`.
- Optional Linux source (`omarchyTheme`, using base `sed`/`awk`) reads the active Omarchy theme colors from `~/.config/omarchy/themes/` and syncs them to VisBridge over the local WebSocket.
- Tap the widget to open the 3-tab settings screen (`Style`, `Signal`, `Bridge`).
