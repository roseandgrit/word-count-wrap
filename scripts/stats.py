"""Counts words per person from my-data/records.jsonl.
  python3 scripts/stats.py --list                  everyone, biggest first, before any marking
  python3 scripts/stats.py [--divisor 90] [--top 5]  stats after my-data/people.json is filled in
people.json: {"me": "Your Name", "out": ["Mom", "Dr. Smith"], "merge": {"christeenah": "Christina"}}
"""
import json, os, sys, collections, datetime as dt
from common import DATA
recs = [json.loads(l) for l in open(os.path.join(DATA, 'records.jsonl'))]
cfg_path = os.path.join(DATA, 'people.json')
cfg = json.load(open(cfg_path)) if os.path.exists(cfg_path) else {}
merge, out = cfg.get('merge', {}), set(cfg.get('out', []))
for r in recs: r['person'] = merge.get(r['person'], r['person'])
if '--list' in sys.argv:
    tot = collections.Counter()
    srcs = collections.defaultdict(set)
    for r in recs: tot[r['person']] += r['words']; srcs[r['person']].add(r['source'])
    for p, w in tot.most_common():
        if w: print(f"{w:>9,}  {p}  ({', '.join(sorted(srcs[p]))})")
    sys.exit()
keep = [r for r in recs if r['person'] not in out]
days_all = sorted({r['ts'][:10] for r in recs})
a = sys.argv
divisor = float(a[a.index('--divisor') + 1]) if '--divisor' in a else None
top_n = int(a[a.index('--top') + 1]) if '--top' in a else 5
start = dt.date.fromisoformat(cfg.get('start', days_all[0])); end = dt.date.fromisoformat(cfg.get('end', days_all[-1]))
span = (end - start).days + 1
total = sum(r['words'] for r in keep)
per = collections.defaultdict(list)
for r in keep:
    if not r['person'].startswith('GROUP: '): per[r['person']].append(r)
ranked = sorted(per, key=lambda p: -sum(r['words'] for r in per[p]))
def hour(h): return f"{(h % 12) or 12} {'AM' if h < 12 else 'PM'}"
people = []
for i, p in enumerate(ranked, 1):
    R = per[p]; w = sum(r['words'] for r in R)
    if not w: continue
    day = collections.Counter(); hrs = collections.Counter(); me = them = 0
    for r in R:
        t = dt.datetime.fromisoformat(r['ts']); day[t.date()] += r['words']; hrs[t.hour] += 1
        if r['who'] == 'me': me += r['words']
        else: them += r['words']
    ds = sorted(day); best = cur = 1
    for x, y in zip(ds, ds[1:]):
        cur = cur + 1 if (y - x).days == 1 else 1; best = max(best, cur)
    big = day.most_common(1)[0]
    people.append(dict(rank=i, name=p, words=w, per_day=round(w / (divisor or span)), days=len(day), span=span, streak=best,
        big_day=big[0].isoformat(), big_day_words=big[1], prime=hour(hrs.most_common(1)[0][0]),
        me_pct=round(100 * me / (me + them)) if me + them else 0, sources=sorted({r['source'] for r in R})))
day_all = collections.Counter(); month = collections.Counter(); hrs_all = collections.Counter(); app = collections.Counter(); me_all = them_all = 0
for r in keep:
    t = dt.datetime.fromisoformat(r['ts'])
    if r['words']: day_all[t.date()] += r['words']; month[t.strftime('%Y-%m')] += r['words']; app[r['source']] += r['words']
    hrs_all[t.hour] += 1
    if r['who'] == 'me': me_all += r['words']
    else: them_all += r['words']
cum = n_most = 0
for q in people:
    cum += q['words']; n_most += 1
    if cum >= 0.8 * total: break
bd = day_all.most_common(1)[0] if day_all else (start, 0)
bm = month.most_common(1)[0] if month else ('', 0)
overall = dict(people=len(people), most_n=n_most, most_pct=round(100 * cum / total) if total else 0,
               days_any=len(day_all), big_day=bd[0].isoformat(), big_day_words=bd[1], big_month=bm[0], big_month_words=bm[1],
               prime=hour(hrs_all.most_common(1)[0][0]) if hrs_all else '', top_app=app.most_common(1)[0][0] if app else '',
               top_app_pct=round(100 * app.most_common(1)[0][1] / total) if app and total else 0,
               apps={k: v for k, v in app.most_common()},
               me_pct=round(100 * me_all / (me_all + them_all)) if me_all + them_all else 0)
res = dict(start=start.isoformat(), end=end.isoformat(), days=span, divisor=divisor or span, total=total,
           per_day=round(total / (divisor or span)), overall=overall, people=people)
json.dump(res, open(os.path.join(DATA, 'stats.json'), 'w'), indent=1)
print(f"{total:,} words, {start} to {end}, about {res['per_day']:,} a day")
o = overall
print(f"{o['people']} people; {o['most_n']} of them are {o['most_pct']}% of the words. Talked to someone on {o['days_any']} of {span} days.")
print(f"Busiest day {o['big_day']} ({o['big_day_words']:,}), busiest month {o['big_month']} ({o['big_month_words']:,}), prime time {o['prime']}.")
print(f"Top app {o['top_app']} ({o['top_app_pct']}%). You wrote {o['me_pct']}% of the words.\n")
cum = 0
for q in people[:max(top_n, 15)]:
    cum += q['words']
    print(f"#{q['rank']:<3}{q['name']:<22}{q['words']:>9,}  {q['days']}/{span} days  streak {q['streak']}  big day {q['big_day']} ({q['big_day_words']:,})  {q['prime']}  you {q['me_pct']}%  [{round(100*cum/total)}% cumulative]")
