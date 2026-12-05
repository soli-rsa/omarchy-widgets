# fizzy

Your open [Fizzy](https://fizzy.do) cards on the home screen, latest activity first.

- Tile: each card with a color bar for its board, its number, column, and age; golden cards get a star. Tap a card to open it, hold it to copy its link, pull down to refresh, and **open ↗** goes to Fizzy itself.
- Full-screen view: search, board chips with counts, **Mine**, Fizzy's **Golden**, **Stalled** and **Postponing soon** views, column chips for the picked board, a ✓ to close a card (with undo), and an input to add a card to the picked board.
- Several Fizzy accounts on one login get account chips to switch between them.
- Setup: type a Fizzy personal access token (profile > API; read + write to close and add cards) on the tile. It is kept encrypted on the phone and never stored in the file.
- Demo: **try it with sample cards** on the tile shows made-up boards and cards, without a token; nothing reaches Fizzy. The store's pictures use it (`screens.txt`).
- Needs no Linux packages: it only makes web requests to app.fizzy.do. Every page of cards Fizzy returns is read, up to eight.
