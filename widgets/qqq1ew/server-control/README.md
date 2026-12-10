# Server Control

Monitor and manage a Minecraft server from an Omalauncher home-screen tile.
The 3×3 tile shows TPS, MSPT, CPU, memory, players and uptime. Its full-screen
view includes server status, player and world controls, moderation, chat, logs
and a console.

The store preview contains synthetic server statistics and a fictional server
only; it does not connect to a real server.

## Requirements

- Install the **Server Control** plugin separately on a supported Paper,
  Purpur, Pufferfish, Leaf, Gale, Airplane, Spigot or CraftBukkit server.
  Download its jar from the
  [plugin releases](https://github.com/qqq1ew/omnicontrol/releases).
- The widget needs the `curl` and `python` Arch packages. The store installs
  them when adding the widget.

## Connect

1. Open the widget and enter the server's HTTPS address, for example
   `https://192.168.1.50:8443` on a home network. The plugin's default HTTPS
   port is `8443`; its HTTP port is not suitable for sending the widget token.
2. For the plugin's self-signed certificate, compare the fingerprint shown by
   `/servercontrol tls` or in `plugins/ServerControl/certificate-sha256.txt`
   with the one shown by the widget, then trust it. A publicly trusted
   certificate can be used without pinning.
3. Enter the API token from the server console or
   `plugins/ServerControl/config.yml`. The widget stores it as a secret on the
   phone, not in this file.

The address is written into the installed widget file so the launcher can keep
the secret token bound to that host. Saving it uses the declared local Python
dependency; the widget locates its own installed file, including the
marketplace-installed filename.

## Access and privacy

The full API token grants administrative access. The console sends arbitrary
Minecraft server commands, so protect the token and only enter it on a device
you trust. A plugin `readonly-token` can be used for viewing data without
write actions.

The widget sends API requests over HTTPS. The plugin's default HTTP listener
is loopback-only; do not expose its plain-HTTP port to the network. For remote
access, use a private VPN or configure a trusted HTTPS endpoint. The widget
does not provide or require a relay.

Player names, IP addresses, chat, logs and server statistics are shown on the
phone. Downloaded logs are saved as plain text in `/sdcard/Download`; TLS
protects them only while being transferred.

## Plugin updates

The widget checks GitHub releases and opens the plugin's release page when a
newer jar is available. Install plugin updates on the Minecraft server
separately; updating this widget does not update the server plugin.
