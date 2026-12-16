# Word Count Wrap

How many words did you exchange this year with the people in your life? This counts them across your texts and apps, then makes a year-in-review card for each of your top people that you can send them, plus one summary card for your whole year.

It started as a bet: someone wanted to prove their partner has a vibrant social life. It turned into a pretty good way to say "you're my #1" with receipts.

## What you need

- Claude Code (the Claude desktop app's Code tab, or the terminal).
- A Mac, for texts (iMessage, SMS, and Android friends' texts) and the WhatsApp desktop app. The other sources work on any computer.
- For Instagram, Facebook and Discord: the Claude in Chrome extension, or the app's data export. Discord also has a fast route with your own login token, which breaks Discord's terms (see [sources/discord.md](sources/discord.md)).
- For email and Slack: the Gmail, Outlook or Slack connector in Claude.

## How to run it

1. Download this repo (green Code button > Download ZIP) and unzip it, or `git clone` it.
2. Open Claude Code in that folder.
3. Paste the contents of [PROMPT.md](PROMPT.md).

Claude asks which apps to count and who counts, tells you what it can already reach, walks you through connecting the rest, and starts any slow data exports first. Then it counts, shows you the list to mark who's in and who's out, and makes the cards.

## Model and cost

Nothing here picks a model. It runs on whatever your Claude Code is set to. Sonnet handles the setup, counting and cards fine; use Opus for the optional "what we talk about" lines if you want sharper picks.

Most of the counting is done by scripts on your computer, which use no tokens. During setup each app is labeled light, medium or heavy, so you choose knowing the cost. The heavy ones are anything read through the browser (Discord, Instagram or Facebook when you skip the export or the fast route). No token estimate yet: one goes here once there is a measured run.

## Privacy

- **Read-only.** Nothing is sent, marked read, or changed in any app. Where reading would show "Seen" to someone, Claude asks first.
- **Your data stays on your computer**, in `my-data/`, which git ignores.
- **You type your own passwords and PINs.**
- **Person cards show one person's numbers each.** Nobody sees how they rank against anyone by name.
- **The summary card shows your top five by name**, so it's for you, or for posting only if they're fine with it. Make it with `--no-names` to show #1 to #5 instead.

## What's in here

| File | What it does |
|---|---|
| [PROMPT.md](PROMPT.md) | The prompt you paste into Claude |
| [sources/](sources/) | One guide per app: how to reach it, collect it, and what it can miss |
| [scripts/imessage.py](scripts/imessage.py) | Texts on a Mac, read-only |
| [scripts/whatsapp.py](scripts/whatsapp.py) | WhatsApp desktop app on a Mac, read-only |
| [scripts/discord.py](scripts/discord.py) | Discord DMs, fast route with your own token, read-only |
| [scripts/stats.py](scripts/stats.py) | Totals, daily average, days talked, streaks, biggest day, prime time, who talked more, per person and for the whole year |
| [scripts/content.py](scripts/content.py) | Emoji, first messages, repeated phrases and a small sample, for the optional card lines |
| [scripts/card.py](scripts/card.py) | One 1080 by 1350 card per person, and with `--summary` one 1080 by 1920 card for the whole year |

Every source writes to the same format in `my-data/records.jsonl`, one row per message: who, when, which app, how many words. Words are counted the same way everywhere, and links, photos, stickers, voice notes and reactions count as zero.
