"""WhatsApp Mac desktop app, read-only. Usage: python3 scripts/whatsapp.py --start 2026-01-01 --end 2026-12-31"""
import os, datetime as dt
from common import ro, words, args, write
s, e = args()
db = ro(os.path.expanduser('~/Library/Group Containers/group.net.whatsapp.WhatsApp.shared/ChatStorage.sqlite'))
q = """select s.ZPARTNERNAME, s.ZSESSIONTYPE, m.ZISFROMME, m.ZPUSHNAME, m.ZMESSAGEDATE + 978307200, m.ZTEXT
from ZWAMESSAGE m join ZWACHATSESSION s on s.Z_PK = m.ZCHATSESSION
where m.ZMESSAGEDATE + 978307200 >= ? and m.ZMESSAGEDATE + 978307200 < ?"""
rows = []
for chat, kind, me, sender, t, text in db.execute(q, (s.timestamp(), e.timestamp())):
    if not text: continue
    group = kind == 1
    person = ('GROUP: ' + (chat or '?')) if (group and me) else ((sender or chat or '?') if group else (chat or '?'))
    rows.append(dict(person=person, source='WhatsApp', ts=dt.datetime.fromtimestamp(t).astimezone().isoformat(), who='me' if me else 'them', words=words(text), text=text))
newest = max((r['ts'] for r in rows), default='none')
print('newest message in the desktop copy:', newest[:16])
write(rows, 'WhatsApp')
