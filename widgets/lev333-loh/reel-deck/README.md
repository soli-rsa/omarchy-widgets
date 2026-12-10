# Reel Deck 2.0 — Tape & Bits

Original Hi-Fi & 16-bit Pixel studio reel-to-reel tape deck media widget for Omalauncher with realistic tape transfer, tactile circular reel scrubbing with backspin, dual analog VU meters, deep customization, and optional **[VisBridge](https://github.com/lev333-loh/vis-bridge)** live spectrum.

## Highlights

- **Two complete graphic modes (`Hi-Fi` / `Pixel`):**
  - **Hi-Fi mode:** studio faceplate, smooth brushed 3-spoke NAB reels, backlit gradient VU meters, and smooth oscilloscope/spectrum rendering (`30 FPS` default, optional `60 FPS`, `15 FPS` in battery saver).
  - **16-bit Pixel mode (`12 FPS`):** native `31×31` `sprite(...)` NAB reels (8 rotation frames + 9 tape-pack levels), symmetrical pixel VU arcs & needles, pixel VFD equalizer modes, sprite transport/gear icons, `Press Start 2P` pixel typography, full 16-bit pixel settings UI, and an optional **`16×16` AGSL Shader cover pixelizer** (`Pixelize cover`). Runs at `12 FPS` during playback and battery saver, `24 FPS` on track swaps/backspin, `60 FPS` only while actively scrubbing, and `0 FPS` when idle.
- **Realistic reel-to-reel mechanics:** constant-area magnetic tape transfer (left supply pack shrinks as right take-up pack grows, with realistic angular speed ratios), flexing tension rollers, capstan & animated pinch roller (always visible above the cover), and vertical reel-drop & tape-thread track-change animation.
- **Tactile circular scrubbing:** spin **either** reel to scrub smoothly (`20s / 36s / 60s` per turn) with synchronized dual-reel rotation, haptic ticks, live themed `position / duration ±delta` badge, single `media("seek", ...)` on release, directional `FFWD`/`REW` spin-burst, and seek-lock buffering protection. Tap either reel to Play/Pause (or launch your last-used player when empty).
- **Deep customization & 3-tab settings (`Style` / `Meters` / `Deck`):**
  - **6 global 1-tap presets** (`Theme`, `Studio`, `Walnut`, `Vintage`, `Luxury`, `Noir`) plus a persistent **`Custom`** slot that remembers and restores your last manual build.
  - **Independent finishes:** 6 chassis finishes (`Graphite`, `Aluminum`, `Theme`, `Walnut`, `Champagne`, `Obsidian`), separate headblock & transport key finishes (`Match deck` or any of the 6), 6 reel finishes (`Silver`, `Black`, `Gold`, `Copper`, `Rose`, `Theme`), and `Outer frame` (`Theme` vs edge-to-edge `Monolith`).
  - **VU & VFD:** 6 VU meter palettes (`Amber`, `Blue`, `Ice`, `Emerald`, `Noir`, `Theme`), 3 needle styles (`Classic`, `Glow`, `Studio`), 3 VU response modes (`Split`, `Punch`, `Stereo`), 3 LED/VFD/scrub-badge themes (`VFD`, `Theme`, `Amber`), and 6 VFD modes (`VU + Bars`, `VU + Dots`, `Mirror`, `Peak hold`, `Wave`, `VU Only`).
  - **Cover & engraving:** `Classic` / `Full` cover frame + custom 14-char deck label (defaults to `"REEL DECK"`).
- **Optional VisBridge integration (off by default):** works 100% natively with a retro 4-digit tape counter and zero WebSocket traffic until **Equalizer** is enabled in the `Meters` tab. Includes English (`en`) and Russian (`ru`) translations.

## Credits

- Inspiration: **[@simple-rail](https://github.com/simple-rail)** (`toca-discos` & `fita-k7`) and **[@tuchnyak](https://github.com/tuchnyak)** (`pixel-vinyl`).
- Special thanks to **[@SimonSchubert](https://github.com/SimonSchubert)** for building **Omalauncher** and the **OWL** widget ecosystem!
