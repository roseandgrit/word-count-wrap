# WhatsApp

**Option A, Mac desktop app (fastest):** the database is at
`~/Library/Group Containers/group.net.whatsapp.WhatsApp.shared/ChatStorage.sqlite`.
Collect: `python3 scripts/whatsapp.py --start 2026-01-01 --end 2026-12-31`
It opens the file read-only. The desktop copy only holds what has synced to the Mac; tell the user the newest message date it found, so they know if it is behind. Opening WhatsApp on the Mac syncs it, but opening a chat marks it read, so let the user do that.

**Option B, any phone:** in each chat, tap the name > Export Chat > Without Media, and save the .txt file into `./my-data/whatsapp/`. Then parse each file: every line starts with a date and time, then the sender, then the text. Lines without a date are the continuation of the line before. The user's own name in the export is how you tell `me` from `them`.
