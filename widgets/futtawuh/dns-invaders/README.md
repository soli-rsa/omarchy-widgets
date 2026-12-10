# DNS Invaders

Your Pi-hole as a pixel shooter. Every query it blocks comes down as an invader and the turret shoots it;
allowed queries fall through to the LAN as green packets. The score is today's blocked queries.

- **Invaders**: each gets a random look; about 1 in 6 falls fast with a streak, and about 1 in 6 wears
  a shell and takes two hits. Results counts them by the blocklist that caught them (ads, malware,
  trackers, your deny list), from each list's address and comment.
- **Bosses**: a domain blocked again and again (4 times in a minute by default) calls a boss with 8
  lives, named after the device on your network that asked for it most.
- **Power-ups**: every 30 allowed packets drop a star (rapid fire), a ringed planet (a laser that clears
  a column) or a comet (three shots fanned out). A swarm of 8 invaders brings a black hole that swallows
  them all.
- **Game over** while blocking is paused (with the time left), off or failed, the blocklists are empty,
  or the Pi-hole doesn't answer. Waves change every hour, a blocklist update upgrades the turret, and
  LAG shows (and packets slow down) when the upstream DNS server takes 150 ms or more.
- **Results**: today's and yesterday's numbers, the busiest hour, the most blocked domain, the noisiest
  device and the invaders down by type; at midnight the tile shows DAY CLEAR.
- **Arcade**: tap the tile for the full screen and press PLAY. CPU FIGHT is a classic march of
  waves; DNS FIGHT sends your Pi-hole's blocked queries diving in live, by name. Two thumb pads at the
  bottom, shields, a raider, the same power-ups, and a top 5 for each. Closing the screen ends the
  match and keeps its score.
- **Demo**: before a Pi-hole is set up (setup › try the demo), or away from it (tap GAME OVER), it
  plays with made-up queries and goes back to the Pi-hole by itself once it answers.

Needs Linux in the launcher and Pi-hole v6 (the `/api` it talks to came with v6).

## Setup

Tap ⚙ on the tile, then in **setup**:

1. **host or ip**: the Pi-hole's address. `http://192.168.1.2/admin` works too; the scheme, path and
   port are taken from it.
2. **api password**: the Pi-hole web password, or an app password from Settings > Web interface / API.
   It's saved to `~/.config/pihole-face/password` (mode 600) in the phone's Linux, never in the
   widget's settings, so it isn't synced to other devices. It's shared with the Pi-hole widget, so if
   that one is set up already there's nothing to type. **forget password** deletes it. A Pi-hole without a password needs none here.
3. **game**: domain names on the invaders, combos, waves, starfield, power-ups, a CRT look, turret
   levels by blocklist size, the demo, and how often a domain must be blocked to call a boss.

## How it works

A small Python script, embedded in the file and run with `python3 -c` every 10 seconds, asks the
Pi-hole for the queries since the last poll and whether blocking is on; every 30 s for today's numbers,
and every 5 min for the busiest hour, top domain and client, and the blocklists' names (for the invader
types). It only runs while the tile's home page or its full screen shows. A match plays on the same feed, so
it makes no extra request or login.

It keeps one API session in `~/.config/pihole-face/invaders-session` (mode 600) and reuses it after a
restart. Logins are capped at 3 per 30 minutes, counted in `~/.config/pihole-face/logins` before each
one is sent, so the Pi-hole's API seats can't fill up; a wrong password waits 30 s before the next try.
When the host or password changes it logs the old session out first.

With **use https** on, the Pi-hole's certificate is not checked, since its own is self-signed.

The preview was drawn from a mock Pi-hole, not a real network.
