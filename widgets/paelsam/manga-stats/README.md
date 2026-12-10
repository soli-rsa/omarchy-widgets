# Manga stats

Home-screen widget and full-screen stats dashboard for [Mihon](https://mihon.app/), read directly from your local automatic `.tachibk` backups (no external tracker or account required).

## Features

- **Home tile (`6x3`, resizable down to `3x2`)**: chapters read, library completion percentage, total reading time, 7-day chapter count, active reading streak, last read manga/chapter, 14-day activity sparkline, and a quick-launch button for Mihon.
- **Full-screen view (`screen`)**:
  - **Summary**: completion ring, total chapters (library + history), reading time, average tracker rating, library breakdown, publishing status counts, 14-day activity graph, and top genres.
  - **Recent**: 15 most recently read manga with last chapter, time spent, and chapter progress.
  - **Top time**: top 10 manga by reading duration.
- **Smart caching**: parses the newest `.tachibk` backup once and caches the JSON in `~/.cache/mihon-stats/stats.json` until a newer backup is created.
- **Bilingual**: English and Spanish (`strings`).

## Setup

1. In **Mihon**, enable automatic backups under **More → Data and storage → Automatic backups** (saves `.tachibk` files into `Mihon/autobackup`).
2. In **Omalauncher**, open **Settings → Permissions → Phone folders** and grant access to your **`Mihon`** folder (or `Mihon/autobackup`).
3. Tap the widget tile to open the full stats view, or pull down to refresh.
