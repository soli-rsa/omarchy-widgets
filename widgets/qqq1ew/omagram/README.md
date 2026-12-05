# OmaGram Widget

An **unofficial** Telegram client for Omalauncher: a home-screen tile with your channel feed, and a full-screen
view with folders, chats, reading, replies, reactions, polls, MTProxy/SOCKS5 and QR sign-in.

It is not made, endorsed or supported by Telegram. It uses the public Telegram API through
[Telethon](https://github.com/LonamiWebs/Telethon) (MIT) and **your own API keys** from
https://my.telegram.org/apps: there are no built-in keys, and sign-in is blocked until you add yours. You are
responsible for your keys and account and for following Telegram's API terms.

- The helper, `omagram.py`, is in `widget.owl` as plain text and is copied to `~/.cache/omagram` on the first run.
- Telethon 1.46.0 is installed there with pip, with its sha256 pinned (`--require-hashes`); its dependencies
  come from pacman.
- Session, chat cache and proxy secret are stored encrypted in `~/.config/omagram` (keys in `~/.local/state/omagram`).
- No daemon: each update is a short process that prints JSON. The chat list, feed and status update once a
  minute; the open chat updates only while it's on screen.
- Downloaded files go to `/sdcard/Download`, where other Android apps can read them.

Source and security notes: https://github.com/qqq1ew/omagram
