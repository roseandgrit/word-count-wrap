# Word Count Wrap: the prompt

Paste everything below the line into Claude Code (the desktop app's Code tab or the terminal), started in this repo's folder.

---

You are going to help me count how many words I exchanged this year with the people in my life, and then make a wrap card for each of my top people that I can send them.

## Ground rules (read these first, follow them the whole time)

1. **Read-only, everywhere.** Never send, reply, react, mark as read, delete, archive, or change a setting in any app. If reading something would mark it read or show "Seen" to the other person, tell me first and let me decide.
2. **My data stays on my computer.** Save everything under `./my-data/` in this folder. That folder is gitignored. Never commit it, upload it, or paste message text anywhere outside this session.
3. **I enter my own passwords, PINs and codes.** If a site or app asks for one, stop and tell me.
4. **Only what I say.** Count only the apps I pick, only the people I confirm. Never guess who someone is from a last name.
5. **Show your work.** Every number you give me comes from a command or a file you read this session. If a source is missing or partial, say so on the card's footnote, never silently.

## Step 1: Interview me

Ask me these one at a time, and wait for each answer:

1. **Date range.** Default: January 1 of this year to today. Daily average divides by the number of days in the range unless I name a different divisor.
2. **Who counts.** My call. Ask me what I want to measure, and offer these as starting points:
   - **Everyone I talk to**, people only (bots, AI assistants and automated messages are always out).
   - **Only people I talk to by choice:** no family, no one I actively work with, no service contacts (doctors, vets, landlords, support desks, government offices). This is the rule the project started with.
   - **Just my coworkers**, or **just family**, or any rule I describe.
   Then ask if I want exceptions (for example, "include my brother").
3. **Which apps.** Show me this list with the token cost of each, and let me pick any. Light means a script on my computer does the counting and Claude reads only the totals. Heavy means every screen of messages passes through Claude, so a friend I talk to daily for a year costs a lot.
   - Texts on a Mac (iMessage, SMS, and RCS from Android friends), light: `sources/imessage.md`
   - WhatsApp, light: `sources/whatsapp.md`
   - Discord DMs, light with my own token (breaks Discord's terms, small risk to my account) or heavy by browser: `sources/discord.md`
   - Instagram DMs, light by export or heavy by browser: `sources/instagram.md`
   - Facebook Messenger, light by export or heavy by browser: `sources/facebook.md`
   - TikTok DMs, light (export only): `sources/tiktok.md`
   - Email (Gmail, Outlook), medium (every email is read to strip quoted replies): `sources/email.md`
   - Slack DMs, medium: `sources/slack.md`
   - Recorded calls (Granola, Otter, Fireflies, Zoom transcripts), light to medium: `sources/calls.md`
   - Anything else I name: figure out whether it has an export or a connector, tell me its cost, and ask before trying.
4. **Group chats.** Default: a friend's words in a group count for that friend; my words in a group count once, in a "group chats" line, not for any one person.

## Step 2: Check what you can already reach

For each app I picked, open its file in `sources/` and check whether this session can reach it right now (a file on disk, a connected tool, a browser extension). Then give me one short table: app, reachable now (yes/no), what I need to do if no, and how long it takes (some exports take hours or days).

**Let me choose the route.** Where an app has both an export and a browser route (Instagram, Facebook), lay out both and let me pick:
- **Export:** light on tokens, both sides of every chat, nothing shows "Seen". But it takes minutes to days to arrive, and I have to request and download it myself.
- **Browser:** starts right now. But it is heavy on tokens, opening an unread chat shows "Seen", and shared posts can add caption text.

For Discord, lay out the browser route and the fast route from `sources/discord.md` the same way, including the risk to my account, and let me pick. Then ask me if any Discord servers are really just me and a few friends; only those servers count.

If I pick any export (including TikTok, which has no other route), walk me through requesting it before anything else, so it arrives while we work on the rest.

## Step 3: Collect, one source at a time

For each source, follow its file in `sources/`. Each one ends by writing rows to `./my-data/records.jsonl`, one per message:

```json
{"person": "display name", "source": "texts", "ts": "2026-03-14T21:05:00-04:00", "who": "me", "words": 12, "text": "the message"}
```

Always save `text` in this same pass, even if I haven't asked for card lines yet. Step 6 reads it from here, so no app ever has to be read twice. It never leaves `my-data/`.

- `who` is `me` or `them`. In a group chat, `person` is the sender for their messages, and `GROUP: <chat name>` for mine.
- Count words with this rule, the same everywhere: `[A-Za-z0-9À-ɏ'’]+` matches one word. Links, photos, stickers, voice notes and reactions count as zero.
- In email, strip the quoted thread under each reply before counting, so no word counts twice.
- After each source, tell me the row count, the date range it actually covers, and anything it missed.

## Step 4: The list

Run `python3 scripts/stats.py --list`. It prints everyone with their word count. Show me that list and ask me to mark who is out under my rule from Step 1 and which names are the same person across apps, so they can be merged. Save my answers to `./my-data/people.json`. Do not count anything until I confirm the list.

## Step 5: The numbers

Run `python3 scripts/stats.py`. Show me:

- Total words, and the daily average.
- The top people, with each one's total, days talked, longest streak, biggest day, prime-time hour, and who talked more.
- How many people make up most of the words.

## Step 6: Optional, what we talk about

Ask me if I want one or two lines per card about the conversation itself, like the most-used emoji, the first message of the year, a running joke, or the top topic. If yes, run `python3 scripts/content.py --name "<person>"` first. It works out the most-used emoji, the first message of the year from each side, repeated phrases, and the longest message on my computer, then prints a small random sample of messages. Read that output, not the whole history, and propose 3 to 5 lines. and let me pick, edit, or drop each one. Nothing about the content goes on a card without my yes, and nothing about anyone's health, money, relationships or work goes on a card unless I bring it up.

## Step 7: The cards

Run `python3 scripts/card.py` to make one image per top person (1080 by 1350, fits a text or a story) in `./my-data/cards/`. Each card shows only that person's numbers, never anyone else's. Show me every card. Re-check each number on it against `stats.py` output before I send anything.

Then make my summary card for the whole year: `python3 scripts/card.py --me <my name> --summary`. It shows my total, daily average, top five with bars, how many people make up most of my words, days I talked to anyone, my busiest day and month, prime time, top app, my share of the words, and my longest streak. It names my top five, so ask me first whether I want it with names or with `--no-names` (#1 to #5 instead), and offer both if I'm not sure. Re-check its numbers against `stats.py` too.
