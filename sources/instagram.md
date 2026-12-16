# Instagram DMs

**Best route, the export (has both sides, timestamps, nothing marked Seen):**
1. Instagram > Settings > Accounts Center > Your information and permissions > Download your information.
2. Pick the Instagram account, "Some of your information" > Messages, format **JSON**, date range to cover the year.
3. It arrives by email in minutes to a couple of days. Unzip it into `./my-data/instagram/`.
4. Each thread is `your_instagram_activity/messages/inbox/<thread>/message_1.json` (and `message_2.json` and so on). Each message has `sender_name`, `timestamp_ms` and `content`. Text in these files is often mis-encoded (latin-1 bytes shown as UTF-8): fix with `s.encode('latin-1').decode('utf-8')` before counting.
5. Skip messages whose `content` is just "Liked a message", "Reacted ... to your message", "sent an attachment", or a shared post or reel's caption.

**Fast route, the browser:** read `instagram.com/direct/inbox/` with Claude in Chrome. Opening an unread thread shows the other person "Seen", so ask first. The message pane scrolls in reverse (`flex-direction: column-reverse`, so `scrollTop` goes negative as you go back in time). Your own messages sit on the right side of the pane. Date separators are the full-width rows. Shared reels add their caption text, so the export is more accurate.

**Save the text on this pass.** Every row gets the message's `text` along with its count, so the card lines in Step 6 never need a second trip through Instagram.
