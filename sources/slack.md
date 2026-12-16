# Slack DMs

Slack is mostly work, so most people in it fall under "anyone I actively work with". Count only the DMs the user names as friends, or a friends-only workspace.

**Needs:** the Slack connector in Claude, signed in to that workspace.

**Collect:**
1. List the user's DMs and group DMs. Ask which people count. Do not read the others.
2. Read each chosen DM's history in the date range, including thread replies. Each message has a `ts` (seconds since 1970) and a `user`.
3. Skip bot messages, join/leave notices, and huddle or call notices.

**Save the text on this pass.** Every row gets the message's `text` along with its count, so the card lines in Step 6 never need a second trip through Slack.

Never post, react, or mark anything read.
