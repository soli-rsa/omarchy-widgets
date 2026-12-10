# Omagara v2.1.1

## v2.1.1 changes

- **Default shading:** MIXED, with only notification cards (48%) and the Alphabet background (35%) shaded, using Theme color. Clock/date/event, alphabet worm, media player, notification headings, app labels, and Search/buttons remain transparent. Existing explicit choices are preserved.

- Alphabet app-row touch and highlight bounds stop before the right alphabet rail, retaining the existing left alignment.
- **Shades → Alphabet background:** Wallpaper dimming while browsing A–Z, on by default (can be disabled), with 35% starting opacity and a live 0–100% slider. The shade uses the configured shade color and participates in the master shade cycle.

## v2.1.0 changes

- **Shades:** Dedicated settings with independent visibility and live opacity controls, including separate media and notification card opacity. Inline Home editor controls adjust each shade beside its content. The master button cycles OFF → MIXED → ALL ON, remembering the custom selection across restarts and backups; Cancel restores the original settings.
- **Home layout:** Optional compact clock and date scaling with the header gap, example notification cards for editing, and consistent Reset button geometry.
- **Appearance:** Added Lexend, Outfit, Space Grotesk and Pixelify Sans fonts, adjustable haptic strength, and clearer settings organization. Reduce motion is now in Alphabet and defaults to ON for new preferences.
- **Compatibility:** OWL 29 (Omalauncher 1.15.0 or newer). Existing contact features, conventional scrolling and saved preferences remain supported.

## v2.0.0 changes

- Add individual contacts to the Alphabet worm from their Contact actions menu. Contacts appear under their current name, with a person icon; tap to open contact actions or hold to move/remove the entry. Only explicitly added contacts appear in Alphabet. Contacts permission and contact search must remain enabled; missing or changed contact identities are not launched. Selections persist and are included in settings exports (up to 100). Phone numbers remain hidden by default; regular typed Search and app pins/folders are unchanged.

- Optional contact search by name or phone number in Search. Enable Search contacts under Apps or directly in Search and grant Contacts in Omalauncher Settings → Permissions. Typed queries combine apps and contacts by relevance; empty Search remains app-only. Contact name matching excludes weak noncontiguous fuzzy matches while retaining strong matches and literal substrings. Compact contact rows display names and per-number Dial and Message actions. Phone numbers and saved action URLs are hidden by default; enable Show contact phone numbers in Apps & search to display them. Contacts with multiple numbers use numbered labels while hidden. Phone-number search and dialing remain available. Other apps and settings exports can still reveal contact information. Tap the contact label for details. Dial opens a prefilled dialer; Message opens the conversation without sending. No direct call, call-history or SMS permission request.
- Adaptive contact actions: Dial and SMS stay visible, with a compact overflow menu for additional services. Telegram and WhatsApp are detected from installed apps and can be explicitly added per contact number; optional +1 conversion handles local US/Canadian numbers. Other services (Signal, Discord, Messenger, Instagram, email and more) use user-provided HTTPS profile/chat links or mailto addresses, with installed-app name suggestions. Choose multiple independent quick actions per contact number. Use the up/down controls in Saved actions to change their order; the same order controls the left-to-right quick actions and which ones fit before overflow. Reordering preserves each action's visibility, destination and backup data. Centered, borderless contact controls use theme-colored phone, message and overflow drawings rather than emoji, with compact installed-app icons (or centered text fallbacks) for services. Fixed 40dp touch targets remain, and actions that do not fit stay available in the contact menu. The add-service form is collapsed until requested. No account membership lookup, account login, automatic messages or extra permissions. Saved actions are local and included in settings exports; keep backups private. Android contact IDs and numbers identify saved actions, so associations may need to be recreated after a device migration.
- Username shortcuts: Messenger accepts Facebook usernames or direct Facebook profile URLs (including numeric profile IDs), Instagram accepts usernames or direct profile URLs, Telegram accepts usernames, and Discord accepts numeric user IDs. Other services retain explicit links. Preview and test the destination before saving; this does not verify account ownership or guarantee that a service opens a chat. Messenger share links are not resolved. Invalid inputs explain the reason and give a supported format or recovery step; valid destinations still need to be tested because format validation does not verify account membership.
- Backup: explicit clipboard feedback and a local file fallback at `~/.config/omalauncher/omagara-settings.json`. Loading either source still uses the existing import validator.
- Requires OWL 29 (Omalauncher v1.15.0 or newer).


## v1.9.5 changes

- **Default font:** Launcher is now the default face font. Existing installations receive this change once; subsequent font choices remain saved. Optional downloadable fonts include Lexend, Outfit, Space Grotesk and Pixelify Sans.

- **Scrolling defaults:** Smooth alphabet opening is now OFF and static app-list scrolling is ON, with the existing 1-row step and vibration OFF defaults. Existing installations receive the two changed preferences once; later user selections are preserved. Fast flicks still coast smoothly. Revisit these defaults if the OWL engine's 60 FPS limit is lifted.

- **Shortcut names:** Hold a pinned Android shortcut in Search, A–Z, a folder or Omagara Home and choose **Rename shortcut…**. Save a custom name or restore its original name. Names are local to Omagara, are included in settings backups, and determine the alphabetical section. Icons, launch targets and pins remain unchanged; manual moves involving a shortcut are cleared when it changes alphabetical section.

- **Web apps and pinned shortcuts:** Add a website from its browser to the Android home screen and accept the shortcut in Omalauncher. Omagara lists accepted shortcuts alongside installed apps in A–Z and Search. Open them through their original Android shortcut, including standalone web apps where the browser supports them.
- **Organization:** Pin shortcuts to Omagara Home, add them to folders, reorder or hide them from A–Z, and select them as audio shortcuts. Existing native app keys and settings remain unchanged. Shortcuts are not treated as owners of their browser's notifications.
- **Compatibility:** Uses the existing OWL 25 APIs with no additional permissions or packages. Omalauncher must be the default Android launcher for pinned Android shortcuts; browser support depends on whether the browser exposes a standard launcher shortcut or an installed web app.

## v1.9.4 changes

- **Bluetooth battery:** Show the connected Bluetooth audio device name and battery percentage together when the device reports a level. Tap **Allow Bluetooth battery access** to grant permission when needed. No extra polling or packages.
- **Audio shortcuts:** Remove the redundant expanded shortcut heading and use audio shortcut labels in settings. Existing selected apps and saved preferences are preserved.
- **Compatibility:** Uses OWL 25 (available in Omalauncher v1.10.0); the alphabet and scrolling behavior are unchanged.

## v1.9.3 changes

- **Alphabet opening:** Optional gentler 200 ms sine-eased worm entrance, enabled by default in v1.9.3 (OFF from v1.9.5). Turn it off under **Settings → Alphabet → Smooth alphabet opening** to restore the original 160 ms cubic animation. Letter selection and the 110 ms return animation remain unchanged.
- **Static scrolling:** Optional stepped app-list dragging under **Settings → Alphabet → Static app-list scrolling**, disabled by default in v1.9.3 (ON from v1.9.5). The default distance is **1 row** per step; choose **½, 1, 1½ or 2 rows**. **Vibrate on scroll step** is independent and disabled by default.
- **Flick navigation:** A quick flick (at least 1.5 rows of travel and 550 dp/s release speed) resumes the normal smooth coast even in static mode. **Reduce motion** no longer disables app-list coasting; elastic bounce remains suppressed in static or reduced-motion modes. Ordinary continuous scrolling was the default in v1.9.3 and remains available.
- **Performance:** Reuse worm contour calculations; avoid unnecessary per-frame app-list allocations and sorting; update the virtualized row window in smaller increments. Adjust frame-independent momentum and settle behavior without changing the existing gesture and app-editing paths.
- **Engine:** Remains compatible with OWL 21, with the 60 FPS cap unchanged. No new permissions or packages. Runtime smoothness and frame pacing still depend on the phone.



Niagara-inspired OWL 29 home face for [Omalauncher](https://github.com/SimonSchubert/omalauncher). No additional packages required.

## Features

- **Alphabet:** Elastic A–Z navigation with optional entrance smoothing and stepped app-list scrolling (adjustable step size and optional haptics), smooth fast-flick coasting, frequently launched app previews, per-letter app ordering, a Settings cog and optional opposite-edge input.
- **Apps:** Buffered full-height browser with elastic ends, adjustable scale, padded A–Z headings, and two compact bottom settings actions under a Settings heading. Holding the cog previews only Omagara settings and Omalauncher settings. Empty Search places the most recently opened app first.
- **Notifications:** Grouped cards, optional per-app hiding (Omagara only) and alert compression, optional timestamps, swipe feedback, expandable actions/replies, and native scrolling with the rest of the home page.
- **Appearance:** Clock, date and event alignment with the notification column (or screen center), automatic centering when the home alphabet is hidden, adjustable text/shade colors, opacity, and corners.
- **Settings:** Home, Clock, Apps, Alphabet, Notifications, Appearance, Shades, Holidays, and Backup; 12/24-hour time, icons, fonts, and vibration strength. Reduce motion lives in Alphabet and defaults to on.
- **Media:** Optional native playback and connected-device preview, compact by default. Home editing offers a separate **Expand/Compact** toggle and smaller **↕ Art size** handle with Reset. Dragging adjusts compact album artwork from 32 to 52dp without changing modes; expanded mode retains its larger artwork, song details, and Bluetooth output information. Pinned apps and notifications reflow below. The audio shortcuts chevron remains independent of preview size and play/pause. Bluetooth outputs show the device name and battery percentage on one line when available.
- **Utilities:** Calculator in Search, calendar, next alarm, timer, stopwatch, and world clocks.

Slide onto the cog below the last alphabet letter (with haptic feedback) to navigate to the bottom settings menu. Select Omagara settings or Omalauncher settings there. On **Home**, hold Search to enter edit mode; holding Search while browsing the alphabet still opens Omagara settings.

Time format, **Abbreviate weekday and month**, and **Show battery percentage beside date** are independent controls under **Clock** in Omagara settings. Both toggles default OFF (`Monday, November 16`). Abbreviation only shows `Mon, Nov 16`; battery only shows `Monday, Nov 16 100%`; both ON show `Mon, Nov 16 100%`. Battery uses the native Android source. OWL does not expose Android's system time format. **Home** offers two buttons to set the persistent default: Omagara (`home.home-page = 0`) or the original tile home (`home.home-page = 1`). An optional background command changes `~/.config/omalauncher/style/style.toml` without opening a terminal. Omagara displays success or failure in Home settings and saves a backup. Omalauncher Linux is required for these two buttons, not for the face itself. Separate page-navigation buttons do not change the default. World clocks appear under Clock, corner rounding under Appearance, and export/import/reset under Backup.

## v1.9.2 changes

- **Pinned-app notification clearing:** Expanded pinned-app notification stacks show a per-app **Clear all** action. It dismisses only that application's clearable alerts for the same Android profile, including notifications hidden behind Show more; it leaves other apps and ongoing/non-dismissible alerts untouched.
- **Consistent icon theme overlays:** Pinned app icons, notification app icons, and pin-movement previews use the existing **Theme overlay** and its opacity setting, matching the alphabetical app list and preserving launcher monochrome-icon behavior.
- **Music shortcuts:** Expanded Music apps now show a small themed app icon beside each shortcut name. Shortcut shading follows the media-player shade setting, including **All Shades OFF**, rather than applying a permanent background.
- **Tighter Home layout:** Reduce the default spacing between Home content modules from 6dp to 4dp, without changing saved Alerts-gap adjustments.

No new permissions or packages required.

## v1.9.1 changes

- **Inline shade visibility:** Home editing now offers individual eye/slashed-eye controls beside the clock, alphabet Worm, media player, notification headings and cards, pinned app labels (when present), and Search/buttons. Shades toggle immediately; Home ✓ saves changes, while × restores their previous values. Tap an individual shade eye to open its local live opacity slider beside the surface; hold the eye to toggle visibility directly. Compact header scaling defaults to on and can be toggled in Home editing. A non-interactive example notification appears in Home editing when no real card is visible. The Shades settings category also offers individual opacity, visibility, and reset controls.
- **All Shades shortcut:** The Home editing button and Shades settings share the OFF → MIXED → ALL ON cycle across all shade categories, including temporarily hidden surfaces. MIXED restores the most recent individual visibility choices; if none have been saved, the default mixed style (notification cards and Alphabet background) is restored. Individual opacity values are untouched. The mixed selection persists across restarts, is included in settings backups, and is restored by Home edit Cancel.
- **Cleaner Home editor:** Relocate the Worm position handle and its shade eye beneath pinned apps, above pin-row alignment controls. Remove it from the clock area. Place the notification-card eye beside Alerts gap instead of over notification content.
- **Clock and date:** Expand the clock shade to the full Home content width, keep the clock inside the shade at its smallest size, allow the compact date/battery row to align right, and increase spacing before the battery percentage.
- **Media artwork:** Tapping the album art opens the current media app, like tapping the song details.
- **Compatibility:** Keep previous preferences, older settings imports, and existing Home editing behavior. No new packages or permissions.

## v1.9 changes

- **Date & battery:** Independent optional weekday/month abbreviation and native battery percentage in the date header; both default OFF. Old settings backups without either toggle still import.
- **Home edit controls:** Hold Search on Home, use Settings → Home → Edit Home layout, or hold a pinned app/folder and choose **Move app…** / **Move folder…**. Search becomes **✓ Save** with a Settings cog above; **× Cancel** appears to the left of ✓ when the alphabet is on the right, and to the right when it is on the left, while ✓ stays at Search's original location. In Home edit mode, drag any pinned app or folder immediately with one gesture, without first tapping it; dragging another pin commits the previous preview. Tapping a pin still selects its row for alignment. ✓ saves the session; × restores its original layout and spacing. No inline ✓/× beside Home pins. Alphabet app-move ✓/× now appear in the Search position, mirrored with the alphabet side; they no longer travel beside the floating app.
- **Layout editor:** Drag the body of **↕ Clock gap**, **↕ Alerts gap**, **↕ Art size** (while media or connected shortcuts are visible), or **↕ Worm** directly for continuous adjustments. Slim handles emphasize the active drag. Clock and Alerts have temporary edit-only clearance lanes so they do not cover the date or notification heading. During Home editing, the Worm adjustment handle sits beside the clock rather than over media or pinned apps, on the clock's right for a right-side alphabet and on its left for a mirrored alphabet. Compact clock mode reserves space for it. With the clock/date/event header disabled, the Worm handle remains accessible at the screen edge. Every handle retains its own **Reset**, affecting only that position. The Home destination outline is lighter and inset. The temporary clearance vanishes on ✓ Save or × Cancel. The Worm handle appears in Home editing and in explicit Alphabet layout editing, including while moving an app there. It stays hidden for ordinary long-press app moves outside the editor, and leaving Alphabet browsing cancels an unsaved app move. Alphabet retains its separate Done and app-move controls.
- **Header:** **Clock settings → Compact clock & date** switches between full and one-line clock/date layouts. A compact/expand control also appears temporarily while editing the Home layout or moving a home pin, never during normal use. The clock font scales to available height, width, and tightened Home spacing (minimum 18dp; compact minimum 14dp).
- **A–Z placement:** Move an app horizontally to keep its icon on the right; left remains the default. Side choices persist per app, independent of Search, home pins, and vertical ordering. While an alphabet app move is active, the worm no longer accepts navigation gestures. The normal hold-menu **Move app…** action and **Edit Alphabet layout** use the same full-list move mode. In Alphabet layout editing, dragging any app immediately selects and moves it, without an initial tap. Starting a drag on another app commits the previous preview automatically; the selected app remains within its own letter. Drag an app near the top or bottom edge and keep holding it there to scroll continuously without moving your finger, driven by OWL's frame callback. Scrolling stops when the app moves away from the edge, the drag ends, or the selected letter's boundary is reached; it never crosses into another letter. If the resulting order matches the position without that app's manual overrides, saving removes its manual-position marker (the small line beside the app). Holding or dragging a second app commits the current move and switches to it. Alphabet move ✓/× replaces Search until the current preview is saved or cancelled.
- **Home pin-row alignment:** Pinned rows default left-aligned. During Home editing, tap a pinned app or folder to select its row: **Row →** shifts that row right and **← Row** shifts it left. **All →** shifts all pins right (including mixed layouts), changing to **← All** once all pins are right. The buttons sit below the pinned rows and appear only during editing. Their arrows reflect the side actually displayed, including when rows with different prior alignments were joined. Alignment changes are available only inside Home edit mode; the Home pin hold menu still offers **Move app…** / **Move folder…** to enter editing, while **Apps → Pinned apps & folders** retains pin management and row grouping. An individual horizontal stack moves together without reordering its members; standalone pins move independently. Alignment persists across restarts and existing v1 settings backups. Automatic wraps follow the stack's alignment. Moving a pin into another stack inherits that stack's alignment; splitting it into its own row keeps its preference. The Home × restores row alignments from the start of that edit session. **Left-aligned standalone rows retain icon → text**; right-aligned standalone rows display text → icon so the icon is closest to a right-side alphabet. Stacked icon order is unchanged, and the floating move preview uses the matching label orientation.

- Default to **Most used**, with Alphabetical still selectable. A one-time upgrade migration switches existing saved sort choices to Most used; later manual selections are preserved.
- Long-press an A–Z app and choose **Move app…**. The original row lifts with a spring and subtle floating motion. Drag vertically or tap a destination; surrounding apps spring into their projected positions and an outline marks the snap slot. Inline **✓** saves; **×** discards the preview. Only that letter's order changes; Search remains automatic.
- A slim accent line marks moved apps; long-press one to **Reset automatic position**.
- Replay per-app moves without freezing the other apps' automatic sorting. Hidden, work-profile, and cloned apps retain distinct keys; Search is unaffected.
- Export, import, and reset manual moves and media preview size in settings; older v1 backups remain accepted and default the media preview to compact.
- Create named folders by holding an app or using **Apps → Manage folders**. Add/remove apps, rename/delete folders, and move folders or their app entries up/down.
- Named folder rows follow the last A–Z app section, before Settings, with a folder silhouette and a centered 2×2 preview of installed app icons. Tap a folder to open a floating, scrollable popup with normal app actions; hold the row to edit it.
- A single folder shortcut above the worm's Settings cog jumps to the folder section. The worm keeps its original overall height regardless of folder count, and the cog stays at the bottom.
- Fix worm hit testing between the last letter, folder shortcut and settings cog so the letter no longer reactivates at the boundary.
- Pin apps and folders without a fixed total limit. Horizontal rows automatically wrap to fit the available screen width, while standalone pins show labels and stacks hide them. **Move app…** previews a magnetized grid in the actual home layout: the lifted icon floats while neighbors shift aside, an outlined slot shows the drop location, and release snaps there. The floating preview uses the destination's icon and label layout; joining a stack hides the label; the global Home ✓/× buttons control saving and canceling. Move controls, target highlights, and drop outlines follow Appearance → App labels corner rounding (square when OFF). Horizontal drag targets follow the hovered icons, not fixed-width steps; only the selected pin changes stacks. Moving downward can make that pin a standalone row without detaching neighbors. ✓ saves the projected order and row breaks; holding another pinned app or folder saves the current arrangement and immediately selects the held pin for movement. Native shortcuts and folder assignment remain available. Pin or unpin a folder from the folder manager or editor; tapping its home pin opens the same folder popup as the alphabetical browser. Renaming keeps the pin, and deleting the folder removes it. Pinned apps show a theme-accent notification dot when alerts are present; tap it to expand notifications or hold it for the app menu.
- Home is one vertically lazy-scrolling document: clock, date, calendar event, media, flexible pinned rows and native notification cards move together, while the alphabet worm and Search remain fixed. Clearing an alert reflows the rest upward. The old notification-start setting is retired from the UI but remains accepted in older settings backups.
- Folders persist in settings backups without removing their apps from the normal app list or Search.

## v1.8 changes

- Hide apps from the alphabetical worm while keeping them accessible in normal Search. Sort apps within letters by recent launcher usage.
- Adjust notification start height automatically or manually. Hide selected apps' notifications only in Omagara, or compress repetitive alerts. Hidden notifications remain in Android's shade and are unaffected by Omagara Clear all.
- Keep a compact media player with two-line song titles, fixed play/pause control and simple chevrons by default. Home settings can independently expand the media/Bluetooth card, and a temporary smaller Home editing handle adjusts artwork size without changing the selected compact/expanded mode. Expand audio shortcuts manually using their existing chevron when external audio is connected.
- Align the clock, date and event with the media/notification column by default, or choose screen center. Hiding the home alphabet centers the content automatically.
- Keep left/right alphabet input independently configurable. Identify duplicate app names by icon, package ID and profile in settings.
- Preserve older settings backups and the existing notification gestures, holidays and Reduce Motion support.

## v1.7 changes

- **Shading:** Independent opacity for the clock/header, alphabet, media player, notification headings/cards, app labels, and Search/X buttons. Theme, grey, black, white, or custom hex shade color.
- **Text:** Custom hex text colors and readable high-contrast defaults.
- **Corners:** Restored compact header and notification-card rounding, refined alphabet-worm caps, and added an all-on/all-off rounding control.
- **Gestures:** Passive L-shaped six-dot swipe hint (optional), better separation from notification scrolling, and scrollable empty footer area.
- **Controls:** Independent Left/Right placement for alphabet and Search, plus X position (follow Search, Left, or Right). X aligns with Search when placed on the opposite side.
- **Settings:** Save/export the new appearance and navigation preferences, while retaining compatibility with older backups.
- **Default-home command:** Retains the upstream v1.6.1 inline command for transparent store review.
- **Holiday Easter eggs:** Enabled by default on Halloween (Oct 31), Christmas (Dec 25), and New Year's Day (Jan 1), using the phone's local date. Tap the small decoration near Search for a one-time animation (rolling pumpkin, snowfall, or fading gold sparkle). Opening the alphabet re-arms it. Preview each holiday or turn off the feature under Holidays. Reduce Motion skips the animations.

## v1.6 changes

- **Clock:** Added manual 12-hour and 24-hour display (24-hour default) for the home clock, alarms, calendar, and world clocks. Removed the unsupported System option; older System preferences import as 24-hour.
- **Notification timestamps:** Added a show/hide toggle and formatting that follows Omagara's clock choice.
- **Notification alignment:** Reserved the expand arrow's 44dp slot so timestamps stay put for both expandable and ordinary notifications.
- **Notification pull:** Added matching 64dp rubber-band resistance and 240ms rebound at the header and scroll footer, respecting Reduce Motion. Native scrolling and swipe actions remain intact.
- **Settings layout:** Replaced the long settings page with Home, Clock, Apps, Alphabet, Notifications, Appearance, and Backup categories. Added clear ON/OFF states, selected options, and live clock-format examples.
- **Settings navigation:** Removed nested expanding menus. World clocks live under Clock, corner rounding under Appearance, and import/export/reset under Backup.
- **Default home:** Distinguished temporary page navigation from the persistent Omagara (page 0) or original tile home (page 1) setting.
- **Default-home actions:** Replaced clipboard-only and full-screen terminal controls with optional background updates to `style.toml`, backup creation, and in-page success/error feedback. Omalauncher Linux is required only for those actions.

## Limitation

OWL animations are capped at 60 FPS, including on 90/120 Hz displays. Higher frame rates require an Omalauncher engine change.
