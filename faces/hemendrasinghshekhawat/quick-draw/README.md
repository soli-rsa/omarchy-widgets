# Quick Draw

A full-page, KISS Launcher–inspired face for Omalauncher with history-first search, fuzzy letter highlighting, inline calculator, direct URL opening, app & web search shortcuts, system toggles, editable tags, and two-way KISS Launcher JSON import/export.

## Features

- **Unified cross-source search:** Search installed apps, contacts, calendar events, active notifications, and system toggles from one bottom-anchored search bar, or switch tabs (`All`, `Apps`, `Notifs`, `Events`, `People`, `Search`).
- **Search tab & custom `@` shortcuts:** Query enabled search providers and installed searchable apps (with their real app icons) directly from the `Search` tab, or jump straight to any provider with a customizable trigger symbol (e.g. `omarchy @x`, `@y lo-fi`, `headphones @a`).
- **Direct URL opening:** Typing a domain or link (like `youtube.com`, `omarchy.org`, or `localhost:3000`) promotes a direct **Open** card and opens it straight away on Enter instead of sending it to a search engine. Add a shortcut like `@d` to explicitly search for a URL instead.
- **Inline calculator & phone actions:** Type math expressions (including percentages like `15% of 240`, powers, and `sqrt`) to compute and tap/Enter to copy, or type a phone number to call, message, or save as a contact.
- **History & favorites dock:** Bottom-to-top thumb-friendly list supporting Frecency, Recent, Most Used, and Time-of-Day sorting, plus a customizable favorites & tag dock with emoji and text tags, local app renaming, custom search aliases, Android app shortcuts, hide app, and exclude from history.
- **Configurable layout & Omarchy theming:** Reorder sections (`Results`, `Sources`, `Search`, `Dock`), toggle wallpaper glass, compact rows, hide-history-on-idle, and dropdown vs. tab-strip source picker. Follows your active Omarchy theme automatically.
- **Two-way KISS Launcher JSON compatibility:** Import your tags, favorites dock, hidden apps, history exclusions, history mode, and search providers from a KISS Launcher JSON export — via clipboard, paste box, or an optional `~/.config/omalauncher/quick-draw-kiss.json` file — and export back to KISS JSON anytime.

## First run

1. Install from the Omalauncher store or copy `face.owl` into `~/.config/omalauncher/widgets/`.
2. On first boot, either tap **Import from clipboard** / **Paste JSON** to restore a KISS Launcher backup, tap **Start fresh**, or drop a KISS JSON export at `~/.config/omalauncher/quick-draw-kiss.json` (on Linux-enabled installs) for automatic import.
3. Open **Settings** (gear icon) anytime to customize layout order, search providers, shortcut triggers, tags, and KISS import/export.

## Privacy & requirements

Runs zero shell commands and requires no Arch packages — works on Android with or without Linux installed (the optional local JSON file hook is skipped cleanly when Linux is not present). All tags, dock items, history, and preferences stay on the device in Omalauncher's persisted state.
