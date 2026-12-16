# Texts on a Mac (iMessage, SMS, RCS)

**Works if:** you have a Mac signed in to Messages, and your iPhone forwards texts to it (Settings > Messages > Text Message Forwarding). Android friends' texts arrive as SMS or RCS and are in the same database.

**Reach check:** `ls ~/Library/Messages/chat.db`. If macOS refuses, the app running Claude needs Full Disk Access (System Settings > Privacy & Security > Full Disk Access). The user turns that on, not Claude.

**Collect:** `python3 scripts/imessage.py --start 2026-01-01 --end 2026-12-31`

The script opens the database read-only, so nothing is marked read and nothing is sent. It skips reactions (tapbacks) and pulls text out of newer messages that store it in a binary field. Names come from your Contacts.

**Gaps to tell the user about:**
- If forwarding was off for a while, the Mac never got those texts. Compare one Android friend's thread on the phone against the Mac to check.
- If "Messages in iCloud" is off, the Mac may only hold what arrived while it was on.
- Numbers not in Contacts show as the last 4 digits. Ask the user who they are only if they rank high.
