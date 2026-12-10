# riso

Home as a zine fresh off a risograph: newsprint paper, indigo ink for the words, fluorescent pink and riso blue for
what should jump out, a yellow drum for highlights. Every heading is printed twice, the pink pass a little out of
register with the ink, and behind it all lies the print itself, a halftone sun over a halftone sea.

A zine is printed once, so Riso keeps its own inks and its own print in every Omarchy theme, light or dark. It takes
the whole screen, the status bar's place too: the masthead has the time, the day and the battery.

Along the bottom are four index tabs. Tap one, or swipe sideways anywhere, and the page turns: the old one slides
away, and the next is printed in block by block, the pink pass landing in register a moment after the ink. A swipe
is the turn itself, and let go early the page settles back.

- **Cover**: the day's front page. The date, large; the weekday and the weather on a slip of paper; what's still on
  today, from the phone's calendar and Basecamp's schedule; the day's question; the newest headlines; Basecamp's
  counts, stamped, once it's connected; and six apps.
- **Think**: a philosophical question a day, from sixty, with who asked it, the idea, the case for and against side
  by side, and something to sit with. ‹ › step back through the days. Nothing is fetched.
- **News**: AI, technology, biology and health research headlines from public feeds, newest first, by topic. Tap a
  story for its summary, then **Read it**; pull down to fetch again.
- **Desk**: Basecamp. Your to-dos, due today, late and coming up, with a ring to tick one off in place; and your
  inbox, the Hey! menu and your @mentions together, unread first.

Tap the time in the masthead to switch between a 12-hour and a 24-hour clock.

## What it asks for

- **The calendar**: tap the Today card and Android asks whether Riso may read your calendars. Until then the card
  says so.
- **The place**: the weather is wttr.in's, by your network's whereabouts. Tap the weather slip to let it use the
  phone's rough location instead, which is then sent to wttr.in as two decimals of latitude and longitude. °F where
  that place uses it, °C elsewhere.
- **Your apps**: the dock looks for Phone, Messages, Gmail, Basecamp (or the calendar, where Basecamp is neither
  installed nor connected), Chrome and Camera among the phone's apps; a link stands in for one that isn't there.

## Basecamp and the news

Both come through shell scripts in Linux. A store face can only be its page, so the face carries the two scripts as
plain text (`let bcCode`, `let nwCode`) and writes each to its file unless the file is that text already:
`~/.local/share/riso/basecamp` and `~/.local/share/riso/news`. Read them there, or in `face.owl`, before you install.

- **Basecamp** signs in through an integration of your own. Tap **Connect** on the Desk: a terminal opens
  `basecamp login`, which has you register an application at launchpad.37signals.com (redirect URI
  `http://localhost:8765/callback`), paste its client ID and secret, and approve it in the browser. The sign-in stays
  in `~/.config/riso/basecamp.json`, readable by you only, and goes only to Basecamp. `basecamp logout` forgets it.
- It reads your Hey! menu, your assignments and today's schedule, and keeps them as JSON in `~/.local/share/riso`.
  The only thing it changes is a to-do you tick off on the Desk. Until you connect, it asks nothing of the network.
- **The news** is read from public RSS and Atom feeds (TechCrunch, The Verge, Wired, MIT Technology Review, Ars
  Technica, STAT, ScienceDaily, Medical Xpress, Nature Biotechnology, Google News and a few longevity sites), at most
  every 20 minutes while the face shows. The feed list is at the top of the script.
- The scripts need jq, curl, netcat, flock and perl, which are in `requires`, so the face offers to install them.

Without Basecamp, the Cover, Think and News work as they are, and the headlines take the room of Basecamp's counts.

MIT. The fonts are Bricolage Grotesque, Fraunces and Space Mono (all OFL), loaded from Google Fonts' repository; the
print is kept in the file.
