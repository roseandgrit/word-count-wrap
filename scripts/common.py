import json, os, re, argparse, datetime as dt
WORD = re.compile(r"[A-Za-z0-9À-ɏ'’]+")
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'my-data')
def words(text): return len(WORD.findall(text or ''))
def ro(path):
    import sqlite3
    return sqlite3.connect(f"file:{path}?mode=ro", uri=True)
def args():
    p = argparse.ArgumentParser()
    p.add_argument('--start', required=True); p.add_argument('--end', required=True)
    a = p.parse_args()
    s = dt.datetime.fromisoformat(a.start).astimezone(); e = dt.datetime.fromisoformat(a.end).astimezone() + dt.timedelta(days=1)
    return s, e
def write(rows, source):
    os.makedirs(DATA, exist_ok=True)
    path = os.path.join(DATA, 'records.jsonl')
    keep = []
    if os.path.exists(path):
        keep = [l for l in open(path) if json.loads(l)['source'] != source]
    with open(path, 'w') as f:
        f.writelines(keep)
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    if rows:
        ts = sorted(r['ts'] for r in rows)
        print(f"{source}: {len(rows)} rows, {ts[0][:10]} to {ts[-1][:10]}")
    else:
        print(f"{source}: 0 rows")
