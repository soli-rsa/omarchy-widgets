# Mail

An Omalauncher mail client with a home-screen unread count and a full-screen
inbox. It supports multiple accounts, search, reading, marking messages read or
unread, replies, composing, deleting to trash, and downloading attachments.

## Setup

Install the widget from the store and tap **Connect mail**. The setup wizard
guides you through adding or replacing an account.

- Gmail and other providers use IMAP/SMTP. Some providers require IMAP to be
  enabled and an app-specific password.
- Microsoft accounts use Microsoft Graph sign-in with a device code through
  Pimalaya's open-source Ortie client. Ortie is downloaded from its pinned
  `v3.1.0` release and checked against a platform-specific SHA-256 digest.
- Other providers can use the wizard's standard IMAP/SMTP configuration.

The widget needs the `himalaya`, `python`, and `age` Arch packages; the store
installs them when the widget is added.

## Privacy and storage

Account configuration and OAuth tokens are encrypted with age in local app
storage. The age key also stays on the device, and a decrypted configuration
copy exists only while a mail command is running. Message text cache is
encrypted; cached images are encrypted on disk and decrypted locally for
display. Attachments are saved to the phone's Downloads folder.

External images in HTML messages are **off by default**. Enabling them can
contact sites controlled by the sender and may reveal that a message was
opened. Turn them on only for messages whose senders you trust.

The store preview shows synthetic sample messages only; it contains no data
from a configured mailbox.
