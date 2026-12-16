# Discord DMs

Discord's "Request all of my Data" package only contains messages **you** sent, so it cannot count the other side. Two routes get both sides. Lay out both and let the user pick.

| | Browser | Fast (your own token) |
|---|---|---|
| Speed | Slow: every screen is scrolled and read | Minutes, even for a year of daily DMs |
| Token cost | Heavy: every screen of messages passes through Claude | Light: a script counts, Claude reads only the totals |
| Discord's rules | Within them | **Breaks them.** Discord's terms forbid scripts that act as a user account. There is a small but real risk the account gets flagged or banned |
| Marks things read | Yes, opening a DM marks it read | No |
| What it needs | Claude in Chrome, signed in to discord.com | The user's own Discord token, which they get and save themselves |
| Servers | Yes, channel by channel | Yes, one command per server |

## Fast route: your own token

**Tell the user this before they choose it:** the script uses their own login token to read their own DMs. The token works like their password: anyone who has it is logged in as them. It never goes in chat, never in a file outside `my-data/`, and never to anyone else. The script only reads: it sends nothing, reacts to nothing, and marks nothing read. It still counts as automating a user account under Discord's terms, and the risk to the account is theirs to take or not.

1. **The user gets their token themselves.** In discord.com in their browser: open developer tools, the Network tab, click any channel, pick a request to `discord.com/api`, and copy the `Authorization` request header. Claude does not do this step and never sees the token.
2. **The user saves it** to `my-data/discord.env` as one line: `DISCORD_USER_TOKEN=their-token`. `my-data/` is never uploaded to git (see `.gitignore`).
3. **List the DMs:** `python3 scripts/discord.py --start 2026-01-01 --end 2026-12-31 --list`. It prints each DM and group DM with a message in the date range. Ask the user which ones to count.
4. **Count them:** `python3 scripts/discord.py --start 2026-01-01 --end 2026-12-31 --only "username1,username2"`. Usernames or display names both work. It saves rows, with text, to `my-data/records.jsonl` and prints one line per DM. A year of daily DMs can take several minutes, so run it in the background.
5. **When done,** tell the user they can delete `my-data/discord.env`. Changing their Discord password also makes the old token stop working.

If the script says 401, the token is wrong or expired, and the user gets a fresh one.

## Browser route

**Needs:** Claude in Chrome (the browser extension) in a browser where the user is signed in to discord.com.

**Collect, one DM at a time:**
1. Open `https://discord.com/channels/@me` and list the DMs from the sidebar. Ask the user which ones to count.
2. Open a DM. Opening it marks it read, so check with the user first if it shows unread.
3. Scroll to the top of the date range, collecting as you go. Each message is a `li` element with an id starting `chat-messages-`; its `time` element has the exact timestamp in its `datetime` attribute; the author is in the header of the first message in a run, and follow-on messages in the same run belong to the same author.
4. De-duplicate by message id (the list re-renders while scrolling), then write rows.

**Save the text on this pass.** Every row gets the message's `text` along with its count, so the card lines in Step 6 never need a second trip through Discord.

## Servers

Servers are out by default: a post to a big server is a post to a room, not an exchange with one person. But some servers are really just a few friends talking. Ask the user: "Any Discord servers that are really just you and a few friends?"

**How a named server counts:**
- **One other person posted in the date range:** it counts like a DM with them, the user's words included.
- **More than one other person posted:** the group chat rule. Each friend's words count for that friend, and the user's own words count once, on a `GROUP: <server name>` line.

**Fast route:**
1. `python3 scripts/discord.py --start 2026-01-01 --end 2026-12-31 --list-servers` lists every server, smallest first, with its member count and ID. Show the user the small ones and ask which to count.
2. For each one: `python3 scripts/discord.py --start 2026-01-01 --end 2026-12-31 --server <id>`. It reads every text channel and active thread the user can see, prints who said how much, and names any channel it could not read. Each server's rows are saved on their own, so running a server never erases the DM rows, and re-running one server replaces only that server.

**Browser route:** open the server, then each text channel in it, and collect the same way as a DM (steps 3 and 4 above). Apply the same one-person or group rule.

Archived threads are not read by either route.

## Both routes

Bots (anything with a BOT tag) are out. Servers count only when the user names them (see Servers above).
