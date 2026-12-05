# Zvuk

A home-screen remote for the official Zvuk Android app.

It shows what Zvuk is playing and controls it through the phone's media
session: cover, title, artist, album, progress and duration; play/pause,
previous/next, seeking and ±10 seconds (for podcasts, Zvuk's own −15/+30
seconds in the same place); media volume; a 15/30/60-minute sleep timer. It
also has Zvuk's dislike button and the other buttons Zvuk publishes in its
notification when present, can share the current track and open Zvuk.

## Requirements

- The Zvuk app is installed.
- The launcher has notification access. Android only exposes another app's
  media session with this permission; the widget shows a button that opens the
  setting.

## Notes

- This is a remote, not a full client: the library, search, wave and lyrics
  stay in Zvuk.
- The app's own buttons depend on what Zvuk publishes; the widget does not use
  Zvuk's API, account or tokens.
- There is no like button: Zvuk publishes the same like button whether or not
  a track is in favorites, so the widget couldn't show which it is.
- Playback speed is not offered: Zvuk ignores it through the media session and
  has no speed setting of its own.
- No daemon, no network requests and no personal data.

## License

MIT
