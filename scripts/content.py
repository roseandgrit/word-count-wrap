"""Facts about what you and one person talk about, computed on your computer.
  python3 scripts/content.py --name "Christina" [--sample 150]
Needs the optional "text" field in my-data/records.jsonl. Prints facts plus a small random sample for Claude to read.
"""
import json, os, re, sys, random, collections
from common import DATA
a = sys.argv
name = a[a.index('--name') + 1]
n_sample = int(a[a.index('--sample') + 1]) if '--sample' in a else 150
cfg = json.load(open(os.path.join(DATA, 'people.json'))) if os.path.exists(os.path.join(DATA, 'people.json')) else {}
merge = cfg.get('merge', {})
R = []
for l in open(os.path.join(DATA, 'records.jsonl')):
    r = json.loads(l)
    if merge.get(r['person'], r['person']) == name and r.get('text'): R.append(r)
if not R: sys.exit(f"No message text for {name}. Re-run the collectors; texts and WhatsApp store it, other sources only if they saved it.")
R.sort(key=lambda r: r['ts'])
EMOJI = re.compile('[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]')
STOP = set("""the a an and or but so to of in on at for with from by is are was were be been am it its it's this that these those i me my you your we our they them he she his her him not no yes do did does done have has had just like yeah oh lol lmao omg okay ok im i'm you're that's what when how why who there here then than too very really can could would should will gonna wanna about out up down get got go going know think want need one all some more any if as also still even much""".split())
WORD = re.compile(r"[a-z0-9'’]+")
emo = {'me': collections.Counter(), 'them': collections.Counter()}
phr = collections.Counter()
for r in R:
    emo[r['who']].update(EMOJI.findall(r['text']))
    w = [x for x in WORD.findall(re.sub(r'https?://\S+', '', r['text'].lower()))]
    for k in (2, 3):
        for i in range(len(w) - k + 1):
            g = w[i:i + k]
            if not all(x in STOP for x in g) and g[0] not in STOP and g[-1] not in STOP: phr[' '.join(g)] += 1
first = {who: next((r for r in R if r['who'] == who and r['text'].strip()), None) for who in ('me', 'them')}
longest = max(R, key=lambda r: r['words'])
print(f"{name}: {len(R):,} messages with text, {R[0]['ts'][:10]} to {R[-1]['ts'][:10]}")
for who in ('me', 'them'):
    print(f"top emoji ({who}):", ' '.join(f"{e} x{c}" for e, c in emo[who].most_common(5)) or 'none')
for who in ('me', 'them'):
    f = first[who]
    if f: print(f"first message ({who}), {f['ts'][:16]}: {f['text'][:200]}")
print(f"longest message: {longest['words']:,} words, {longest['who']}, {longest['ts'][:10]}")
print("repeated phrases:", '; '.join(f"{p} x{c}" for p, c in phr.most_common(25) if c >= 5))
random.seed(1)
print(f"\nrandom sample of {min(n_sample, len(R))} messages:")
for r in sorted(random.sample(R, min(n_sample, len(R))), key=lambda r: r['ts']):
    print(f"[{r['ts'][:10]} {r['who']}] {r['text'][:300]}")
