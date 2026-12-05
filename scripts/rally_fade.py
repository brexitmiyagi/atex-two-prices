# Did earlier deal-rumour jumps hold? Close before the event, peak within 5 sessions, then 30 and 90 calendar days later.
import csv, os, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [(dt.date.fromisoformat(r['date']), float(r['close'])) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'atex_closes_jun_dec_2026.csv')))]
def close_on_or_before(d):
    c = [p for t, p in rows if t <= d]; return c[-1] if c else None
EVENTS = [('2026-06-11', 'Q4 FY26 results'), ('2026-08-11', 'SpaceX 10 Aug FCC letter on 5x5 build-out, Anterix statement, Q1 FY27 results'), ('2026-08-21', 'Bloomberg: SpaceX and AST seeking spectrum'),
          ('2026-10-09', 'SpaceX-Grain 800 MHz deal reported'), ('2026-11-26', 'Late-November SpaceX-Anterix reports')]
last = rows[-1][0]
print(f"data ends {last}")
for d, name in EVENTS:
    d = dt.date.fromisoformat(d)
    before = close_on_or_before(d - dt.timedelta(days=1))
    peak = max(p for t, p in rows if d <= t <= d + dt.timedelta(days=7))
    out = []
    for k in (30, 90):
        t = d + dt.timedelta(days=k)
        out.append(f"+{k}d {'n/a (not yet)' if t > last else f'{close_on_or_before(t):.2f} ({close_on_or_before(t)/peak-1:+.0%} vs peak, {close_on_or_before(t)/before-1:+.0%} vs before)'}")
    print(f"{d} {name}: before {before:.2f}, 1-week peak {peak:.2f} ({peak/before-1:+.0%}); " + "; ".join(out))
