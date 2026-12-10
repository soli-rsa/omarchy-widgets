# Orca Hub

A pixel-art multi-agent command center widget for Omalauncher powered by [orca-layerfs](https://github.com/Mola-maker/orca-layerfs) — featuring **original deep-sea ocean-squad pixel mascots** (theme-adaptive, no third-party logos), a closed-loop **Orchestrator & Converge (`SYNC`)** tab, a 16-shard Apache Arrow IPC inter-agent message bus, and a real-time **Worktree Trajectory Graph (`TREE`)**.

## Prerequisites & Install

Install the system packages declared in `requires`:

```bash
pacman -S --needed tmux python-pyarrow python-zstandard
```

Then install the companion `orca-hub` CLI package yourself with `pipx`:

```bash
pipx install git+https://github.com/Mola-maker/orca-layerfs.git
```

Optional SQL analytics support (`orca-hub sql`):

```bash
pipx install --force "orca-layerfs[sql] @ git+https://github.com/Mola-maker/orca-layerfs.git"
```

Verify installation:

```bash
orca-hub doctor
```

## Tabs & Controls

- **Home Tile (`6x5`)**: Animated original pixel Orca whale + live session rows with original ocean-squad pixel mascots, or a squad dock when idle, plus a `SYNC` alert bar when an orchestrated team finishes.
- **`RUN`**: Active tmux sessions, live terminal previews, 1-tap `ASK!` `[ALLOW]` / `[DENY]` permission prompts, `ATTACH`, `SAVE`, `PUB`, `CARRY`, `MSG`, `STOP`.
- **`SYNC`**: Closed-loop Orchestrator feedback, Conflict Radar summary, clean-gated `CONVERGE` (`--apply`), `SYNC + NEXT` (`--apply --continue`), `BRANCH NEXT` (`--continue`), and per-worktree `RESUME`.
- **`+ GO`**: `ORCHESTRATOR` / `DISPATCH` / `FAN-OUT` mode switcher, 3×3 ocean-squad agent selector with subscription readiness badges, LayerFS workspace picker, and multi-line `/command` + local `SKILL.md` composer.
- **`BUS`**: Live Apache Arrow IPC message feed and `@recipient` messaging.
- **`TREE`**: Real-time Worktree Trajectory Canvas, live `TAIL` / embedded interactive `LIVE` terminal, inline `APPEND PROMPT`, per-commit `WORK` / `REVERT`, bounded LRU cache monitor, and archived session ledger.
