# Local widgets

Browse, preview, and restore your Omalauncher home-screen widgets.

## Restore a removed widget

Omalauncher moves removed widget files into `~/.config/omalauncher/widgets/.removed/` instead of deleting them. Select one in the app to see its saved tile preview when available (otherwise it shows the widget description and opening code), then tap **restore & place on home**.

This is especially useful if you accidentally remove a widget you had customized: the app restores the saved file itself, preserving those edits. It cannot recover a file that was permanently deleted from `.removed/`.

The app requires the `python` and `procps-ng` packages.
