"""Discord DMs and group DMs, fast route, read-only, with YOUR OWN token.

  python3 scripts/discord.py --start 2026-01-01 --end 2026-12-31 --list
  python3 scripts/discord.py --start 2026-01-01 --end 2026-12-31 --only "christeenah,greggunleashed"

Read sources/discord.md first: this route breaks Discord's terms and carries a small risk to your account.
The token is read from my-data/discord.env (DISCORD_USER_TOKEN=...) or the DISCORD_USER_TOKEN environment
variable. It is never printed, logged or saved anywhere else. Only GET requests: nothing is sent, reacted to,
or marked read.
"""
import os, sys, json, time, datetime as dt, urllib.request, urllib.error, urllib.parse
from common import DATA, words, write

API = 'https://discord.com/api/v10'
EPOCH_MS = 1420070400000
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36'
KEEP_TYPES = {0, 19}  # normal messages and replies; joins, calls, pins and the like are out

a = sys.argv
def opt(k):
    return a[a.index(k) + 1] if k in a else None
s = dt.datetime.fromisoformat(opt('--start')).astimezone()
e = dt.datetime.fromisoformat(opt('--end')).astimezone() + dt.timedelta(days=1)
only = {x.strip().lower() for x in opt('--only').split(',')} if opt('--only') else None

def token():
    t = os.environ.get('DISCORD_USER_TOKEN', '').strip()
    p = os.path.join(DATA, 'discord.env')
    if not t and os.path.exists(p):
        for l in open(p):
            if l.strip().startswith('DISCORD_USER_TOKEN='):
                t = l.split('=', 1)[1].strip().strip('"').strip("'")
    if not t:
        sys.exit('No token. Put DISCORD_USER_TOKEN=... in my-data/discord.env (see sources/discord.md).')
    return t
TOKEN = token()

def get(path, params=None):
    url = API + path + ('?' + urllib.parse.urlencode(params) if params else '')
    for _ in range(8):
        req = urllib.request.Request(url, headers={'Authorization': TOKEN, 'User-Agent': UA})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                time.sleep(0.4)
                return json.loads(r.read())
        except urllib.error.HTTPError as err:
            if err.code == 429:
                time.sleep(min(float(json.loads(err.read() or b'{}').get('retry_after', 2)) + 0.5, 60)); continue
            if err.code == 401: sys.exit('Discord said 401: the token is wrong or expired. Get a fresh one.')
            if err.code in (403, 404): return None
            raise SystemExit(f'Discord said {err.code} on {path}')
    sys.exit('Gave up after repeated rate limits.')

def snowflake(t):
    return str((int(t.timestamp() * 1000) - EPOCH_MS) << 22)

def name(u):
    return u.get('global_name') or u.get('username') or '?'

me = get('/users/@me')['id']
chans = [c for c in get('/users/@me/channels') or [] if c.get('type') in (1, 3)]
def label(c):
    if c['type'] == 1: return name(c['recipients'][0]) if c.get('recipients') else '?'
    return c.get('name') or ', '.join(name(u) for u in c.get('recipients', []))
def handles(c):
    hs = {label(c).lower()}
    for u in c.get('recipients', []): hs |= {(u.get('username') or '').lower(), (u.get('global_name') or '').lower()}
    return hs

if '--list' in a:
    for c in sorted(chans, key=lambda c: int(c.get('last_message_id') or 0), reverse=True):
        last = c.get('last_message_id')
        when = dt.datetime.fromtimestamp(((int(last) >> 22) + EPOCH_MS) / 1000).date() if last else 'never'
        if not last or dt.datetime.fromtimestamp(((int(last) >> 22) + EPOCH_MS) / 1000).astimezone() < s: continue
        kind = 'DM' if c['type'] == 1 else 'group DM'
        users = ', '.join(sorted({u.get('username') or '?' for u in c.get('recipients', [])}))
        print(f"{kind}\t{label(c)}\t(@{users})\tlast message {when}")
    sys.exit(0)

rows = []
for c in chans:
    if only and not (handles(c) & only): continue
    after, end_sf, n = snowflake(s), int(snowflake(e)), 0
    while True:
        page = get(f"/channels/{c['id']}/messages", {'after': after, 'limit': 100})
        if not page: break
        page.sort(key=lambda m: int(m['id']))
        done = False
        for m in page:
            if int(m['id']) >= end_sf: done = True; break
            if m.get('type') not in KEEP_TYPES or m['author'].get('bot'): continue
            mine = m['author']['id'] == me
            text = m.get('content') or ''
            if c['type'] == 1: person = label(c)
            else: person = ('GROUP: ' + label(c)) if mine else name(m['author'])
            rows.append(dict(person=person, source='Discord', ts=dt.datetime.fromisoformat(m['timestamp']).astimezone().isoformat(),
                             who='me' if mine else 'them', words=words(text), text=text))
            n += 1
        if done or len(page) < 100: break
        after = page[-1]['id']
    print(f"{label(c)}: {n} messages")
write(rows, 'Discord')
