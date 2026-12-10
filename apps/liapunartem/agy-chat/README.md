# Agy Chat

Self-contained OWL app (OWL 29) for **Antigravity CLI (`agy`)** over **Agent Client Protocol (`agy acp --stdio`)** for **Omalauncher**.

## Features

- **Interactive in-chat tool approvals** (`session/request_permission`) — approval card above the composer with command/path preview and Allow / Deny actions (plus push notifications and `⚠` sidebar badge for background sessions).
- **Live persistent ACP sessions** — streaming text, thinking (`agent_thought_chunk`), tool calls (`tool_call` / `tool_call_update`), soft cancel (`session/cancel`), session fork (`session/fork`), and idle worker eviction with transparent `session/resume`.
- **On-the-fly model, thinking level, and mode controls:**
  - 4 modes: `Auto` (`auto`, default), `Edits` (`accept-edits`), `Ask all` (`default`) and `Plan` (`plan`). agy always asks before risky steps; it never runs with `--dangerously-skip-permissions`.
  - Thinking level (`thought_level`): `Low` / `Med` / `High` / `Extra`.
  - Dynamic model list discovered directly from ACP / `agy models` (no hardcoded model IDs).
- **Projects, parallel sessions, working directory (`cwd`)**, Linux file browser, native ACP `image` attachments, and live `agy usage --json` quotas.
- **Automatic localization:** English by default with Ukrainian (`uk`) alternative following the launcher/phone language (`strings { en { ... } uk { ... } }` and `lang()`).

## Prerequisites

- **Linux (Arch)** enabled in Omalauncher with `python` (declared via `requires`).
- **Antigravity CLI (`agy`)** installed in `PATH` and signed in.
- **Git** (`git`) is optional — detected automatically at runtime for `git init` when creating projects.

## How it runs

`app.owl` carries four small Python programs (`acp_client.py`, `daemon.py`, `bridge.py`, `ctl.py`) and writes
them to `~/.cache/agy-chat/` on first start. `daemon.py` keeps chats streaming while the app is closed and exits
after 5 idle minutes.

## Isolated State

- Installed app: `~/.config/omalauncher/widgets/agy-chat.owl`
- Cache & state: `~/.cache/agy-chat/`
- Phone uploads: `~/Downloads/agy-chat-uploads/`
