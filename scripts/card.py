"""One 1080x1350 card per top person, from my-data/stats.json.
  python3 scripts/card.py --me Kiz [--top 5] [--names Christina,Gregg]
  python3 scripts/card.py --me Kiz --summary [--no-names]   one 1080x1920 card for the whole year, everyone together
--no-names shows the top five as #1 to #5 instead of their names, for posting publicly.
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
def render(hp, w, h):
    if os.path.exists(chrome):
        subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                        f'--window-size={w},{h}', f"--screenshot={hp[:-5]}.png", 'file://' + hp], capture_output=True)
    print(hp[:-5] + ('.png' if os.path.exists(chrome) else '.html'))
if '--summary' in a:
    O = S['overall']; names = '--no-names' not in a
    st = max(S['people'], key=lambda p: p['streak']) if S['people'] else dict(streak=0, name='')
    top5 = S['people'][:5]; mx = top5[0]['words'] if top5 else 1
    bars = ''.join(
        f'<div class="row"><div class="who">{html.escape(p["name"]) if names else "#" + str(p["rank"])}</div>'
        f'<div class="track"><i style="width:{max(2, round(100 * p["words"] / mx))}%"></i></div>'
        f'<div class="w">{p["words"]:,}</div></div>' for p in top5)
    wp = S['total'] / WP
    wp_txt = f"{wp:.1f} copies of War and Peace" if wp >= 1 else f"{round(100 * wp)}% of War and Peace"
    month = dt.date.fromisoformat(O['big_month'] + '-01').strftime('%B') if O['big_month'] else ''
    bday = dt.date.fromisoformat(O['big_day']).strftime('%b %-d')
    every = 'Every single day.' if O['days_any'] == S['days'] else f"{O['days_any']} of {S['days']} days"
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;font-family:-apple-system,'Helvetica Neue',Arial,sans-serif;color:#fff;background:linear-gradient(160deg,#14002e,#5b1a8a 55%,#e0457b);padding:70px 80px;display:flex;flex-direction:column}}
.k{{font-size:30px;letter-spacing:6px;text-transform:uppercase;opacity:.85;font-weight:600}}
h1{{font-size:96px;line-height:1;font-weight:800;margin-top:18px}}
.big{{font-size:200px;font-weight:900;line-height:.95;margin-top:28px;letter-spacing:-7px}}
.lbl{{font-size:40px;font-weight:600;margin-top:12px;line-height:1.25}}
.sec{{font-size:30px;letter-spacing:4px;text-transform:uppercase;opacity:.85;font-weight:700;margin-top:40px}}
.row{{display:grid;grid-template-columns:240px 1fr 190px;align-items:center;gap:20px;margin-top:16px}}
.who{{font-size:36px;font-weight:700;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}}
.track{{height:34px;border-radius:17px;background:rgba(255,255,255,.18);overflow:hidden}} .track i{{display:block;height:100%;background:#fff;border-radius:17px}}
.w{{font-size:34px;font-weight:800;text-align:right}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:28px}}
.c{{background:rgba(0,0,0,.28);border-radius:26px;padding:24px 30px}}
.n{{font-size:60px;font-weight:800;line-height:1.05}} .t{{font-size:27px;opacity:.92;margin-top:8px;line-height:1.25}}
.foot{{margin-top:auto;padding-top:24px;font-size:24px;opacity:.85;line-height:1.4}}
</style></head><body>
<div class="k">{fmt(S['start'])} to {fmt(S['end'])}</div>
<h1>{html.escape(me)}'s year in words</h1>
<div class="big">{S['total']:,}</div>
<div class="lbl">words with {O['people']} people. About {S['per_day']:,} a day, or {wp_txt}.</div>
<div class="sec">My top five</div>
{bars}
<div class="grid">
<div class="c"><div class="n">{O['most_n']} people</div><div class="t">are {O['most_pct']}% of all my words</div></div>
<div class="c"><div class="n">{every}</div><div class="t">talked to someone</div></div>
<div class="c"><div class="n">{O['big_day_words']:,}</div><div class="t">words on my busiest day, {bday}</div></div>
<div class="c"><div class="n">{month}</div><div class="t">my busiest month, {O['big_month_words']:,} words</div></div>
<div class="c"><div class="n">{O['prime']}</div><div class="t">my prime time</div></div>
<div class="c"><div class="n">{O['top_app_pct']}%</div><div class="t">of it on {html.escape(O['top_app'])}</div></div>
<div class="c"><div class="n">{O['me_pct']}% me</div><div class="t">everyone else wrote the other {100 - O['me_pct']}%</div></div>
<div class="c"><div class="n">{st['streak']} days</div><div class="t">my longest streak, {'with ' + html.escape(st['name']) if names else 'with one person'}</div></div>
</div>
<div class="foot">Counted across {', '.join(O['apps'])}.</div>
</body></html>"""
    hp = os.path.join(out, 'summary.html' if names else 'summary-no-names.html'); open(hp, 'w').write(doc)
    render(hp, 1080, 1920)
    sys.exit()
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
    render(hp, 1080, 1350)
