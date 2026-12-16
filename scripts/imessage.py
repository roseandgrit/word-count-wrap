"""Texts on a Mac, read-only. Usage: python3 scripts/imessage.py --start 2026-01-01 --end 2026-12-31"""
import glob, os, re, datetime as dt
from common import ro, words, args, write
H = os.path.expanduser
APPLE = 978307200
def norm(h):
    h = h.strip().lower()
    return h if '@' in h else re.sub(r'\D', '', h)[-10:]
names = {}
for p in glob.glob(H('~/Library/Application Support/AddressBook/Sources/*/AddressBook-v22.abcddb')) + [H('~/Library/Application Support/AddressBook/AddressBook-v22.abcddb')]:
    if not os.path.exists(p): continue
    c = ro(p)
    q1 = "select r.ZFIRSTNAME, r.ZLASTNAME, r.ZORGANIZATION, p.ZFULLNUMBER from ZABCDRECORD r join ZABCDPHONENUMBER p on p.ZOWNER=r.Z_PK"
    q2 = "select r.ZFIRSTNAME, r.ZLASTNAME, r.ZORGANIZATION, e.ZADDRESS from ZABCDRECORD r join ZABCDEMAILADDRESS e on e.ZOWNER=r.Z_PK"
    for fn, ln, org, v in list(c.execute(q1)) + list(c.execute(q2)):
        if v: names[norm(v)] = ' '.join(x for x in (fn, ln) if x) or org or ''
def label(k): return names.get(k) or f"unknown ...{k[-4:]}"
def body(text, blob):
    if text: return text
    if not blob: return ''
    b = bytes(blob); i = b.find(b'NSString')
    if i < 0: return ''
    j = b.find(b'+', i)
    if j < 0: return ''
    n = b[j + 1]; k = j + 2
    if n == 0x81: n = int.from_bytes(b[k:k + 2], 'little'); k += 2
    elif n == 0x82: n = int.from_bytes(b[k:k + 3], 'little'); k += 3
    return b[k:k + n].decode('utf-8', 'ignore')
s, e = args()
db = ro(H('~/Library/Messages/chat.db'))
members, chatname = {}, {}
for cid, h in db.execute("select chat_id, h.id from chat_handle_join j join handle h on h.ROWID=j.handle_id"):
    members.setdefault(cid, set()).add(norm(h))
for cid, dn in db.execute("select ROWID, display_name from chat"): chatname[cid] = dn
rows = []
q = """select cmj.chat_id, m.is_from_me, h.id, m.date, m.text, m.attributedBody, m.associated_message_type, m.item_type
from message m join chat_message_join cmj on cmj.message_id=m.ROWID left join handle h on h.ROWID=m.handle_id
where m.date/1000000000 >= ? and m.date/1000000000 < ?"""
for cid, me, hid, d, text, blob, react, item in db.execute(q, (int(s.timestamp()) - APPLE, int(e.timestamp()) - APPLE)):
    if react or item: continue
    ts = dt.datetime.fromtimestamp(d / 1e9 + APPLE).astimezone().isoformat()
    ppl = members.get(cid, set())
    t = body(text, blob).replace('\ufffc', ''); n = words(t)
    if me:
        person = label(next(iter(ppl))) if len(ppl) == 1 else 'GROUP: ' + (chatname.get(cid) or ', '.join(sorted(label(p) for p in ppl)))
        rows.append(dict(person=person, source='texts', ts=ts, who='me', words=n, text=t))
    elif hid:
        rows.append(dict(person=label(norm(hid)), source='texts', ts=ts, who='them', words=n, text=t))
write(rows, 'texts')
