"""One 1080x1350 card per top person, from my-data/stats.json.
  python3 scripts/card.py --me Kiz [--top 5] [--names Christina,Gregg]
Optional my-data/lines.json: {"Christina": ["Most-used emoji: the skull", "First message of the year: hi"]}
Uses Google Chrome headless to render PNGs on a Mac. Elsewhere it leaves the HTML files to screenshot.
"""
import json, os, sys, subprocess, html, datetime as dt
from common import DATA
a = sys.argv
me = a[a.index('--me') + 1] if '--me' in a else 'Me'
top = int(a[a.index('--top') + 1]) if '--top' in a else 5
S = json.load(open(os.path.join(DATA, 'stats.json')))
lines = json.load(open(os.path.join(DATA, 'lines.json'))) if os.path.exists(os.path.join(DATA, 'lines.json')) else {}
pick = a[a.index('--names') + 1].split(',') if '--names' in a else None
people = [p for p in S['people'] if (p['name'] in pick if pick else p['rank'] <= top)]
COLORS = [('#2b1055', '#d53a9d'), ('#0f2027', '#2c7da0'), ('#1b4332', '#74a57f'), ('#3a0ca3', '#f77f00'), ('#590d22', '#e07a5f'), ('#22223b', '#9a8c98')]
WP = 567063  # War and Peace, Project Gutenberg #2600, counted with the same word rule
fmt = lambda d: dt.date.fromisoformat(d).strftime('%b %-d, %Y')
out = os.path.join(DATA, 'cards'); os.makedirs(out, exist_ok=True)
chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
for i, p in enumerate(people):
    c1, c2 = COLORS[i % len(COLORS)]
    them = 100 - p['me_pct']
    talker = 'You out-talked me' if them > p['me_pct'] else 'I out-talked you'
    streak = 'Every single day. Not one day off.' if p['days'] == p['span'] else f"Longest streak: {p['streak']} days in a row"
    extra = ''.join(f'<div class="x">{html.escape(t)}</div>' for t in lines.get(p['name'], []))
    big = dt.date.fromisoformat(p['big_day']).strftime('%a, %b %-d')
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;font-family:-apple-system,'Helvetica Neue',Arial,sans-serif;color:#fff;background:linear-gradient(150deg,{c1},{c2});padding:72px 76px;display:flex;flex-direction:column}}
.k{{font-size:28px;letter-spacing:6px;text-transform:uppercase;opacity:.85;font-weight:600}}
h1{{font-size:92px;line-height:1;font-weight:800;margin-top:16px}}
.big{{font-size:{170 if p['words'] >= 100000 else 190}px;font-weight:900;line-height:.95;margin-top:30px;letter-spacing:-6px}}
.lbl{{font-size:38px;font-weight:600;margin-top:10px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:36px}}
.c{{background:rgba(0,0,0,.28);border-radius:26px;padding:26px 30px}}
.n{{font-size:58px;font-weight:800;line-height:1.05}} .t{{font-size:26px;opacity:.92;margin-top:6px;line-height:1.25}}
.bar{{display:flex;height:20px;border-radius:10px;overflow:hidden;margin-top:14px;background:rgba(255,255,255,.25)}} .bar i{{display:block;background:#fff}}
.x{{font-size:30px;font-weight:600;margin-top:18px}}
.foot{{margin-top:auto;padding-top:20px;font-size:23px;opacity:.85;line-height:1.4}}
</style></head><body>
<div class="k">{fmt(S['start'])} to {fmt(S['end'])}</div>
<h1>{html.escape(me)} + {html.escape(p['name'])}</h1>
<div class="big">{p['words']:,}</div>
<div class="lbl">words between us. That's about {p['per_day']:,} a day.</div>
<div class="grid">
<div class="c"><div class="n">#{p['rank']}</div><div class="t">out of everyone I talk to</div></div>
<div class="c"><div class="n">{p['days']} / {p['span']}</div><div class="t">days we talked</div></div>
<div class="c"><div class="n">{p['big_day_words']:,}</div><div class="t">words on our biggest day, {big}</div></div>
<div class="c"><div class="n">{p['prime']}</div><div class="t">our prime time</div></div>
<div class="c"><div class="n">{round(100 * p['words'] / WP)}%</div><div class="t">of War and Peace, written together</div></div>
<div class="c"><div class="n">{them}% you</div><div class="t">{talker}: me {p['me_pct']}%</div><div class="bar"><i style="width:{them}%"></i></div></div>
</div>{extra}
<div class="foot">{streak}<br>Counted across {', '.join(p['sources'])}.</div>
</body></html>"""
    hp = os.path.join(out, f"{p['name']}.html"); open(hp, 'w').write(doc)
    if os.path.exists(chrome):
        subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                        '--window-size=1080,1350', f"--screenshot={hp[:-5]}.png", 'file://' + hp], capture_output=True)
    print(hp[:-5] + ('.png' if os.path.exists(chrome) else '.html'))
