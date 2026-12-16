# Discord DMs

Discord's "Request all of my Data" package only contains messages **you** sent, so it cannot count the other side. Use the browser instead.

**Needs:** Claude in Chrome (the browser extension) in a browser where the user is signed in to discord.com.

**Collect, one DM at a time:**
1. Open `https://discord.com/channels/@me` and list the DMs from the sidebar. Ask the user which ones to count.
2. Open a DM. Opening it marks it read, so check with the user first if it shows unread.
3. Scroll to the top of the date range, collecting as you go. Each message is a `li` element with an id starting `chat-messages-`; its `time` element has the exact timestamp in its `datetime` attribute; the author is in the header of the first message in a run, and follow-on messages in the same run belong to the same author.
4. De-duplicate by message id (the list re-renders while scrolling), then write rows.

**Save the text on this pass.** Every row gets the message's `text` along with its count, so the card lines in Step 6 never need a second trip through Discord.

Bots (anything with a BOT tag) are out. Server channels are out: a post to a room is not an exchange with one person.

Do not use a Discord user token or a self-bot script. It breaks Discord's terms and can get the account banned.
