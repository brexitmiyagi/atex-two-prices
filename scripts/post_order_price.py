# What the market paid for Anterix after the FCC created the 10 MHz license (18 Feb 2026) and before the satellite
# story: the June 11 results call, where management pointed to satellite spectrum deals and direct-to-device tests.
# Closes from Yahoo Finance's chart API, checked against Seeking Alpha's price history (identical on every date compared).
import os, csv
from inputs import DATA
d = [(r['date'], float(r['close'])) for r in csv.DictReader(open(os.path.join(DATA, 'atex_closes_2026.csv')))]
def span(a, b):
    x = [c for t, c in d if a <= t <= b]
    return f"${min(x):.2f} to ${max(x):.2f}, average ${sum(x)/len(x):.2f} ({len(x)} closes)"
print("day of the FCC order, 18 Feb 2026:", dict(d)['2026-02-18'])
print("19 Feb to 30 Apr 2026 (about ten weeks after the order):", span('2026-02-19', '2026-04-30'))
print("May 2026:", span('2026-05-01', '2026-05-31'))
print("19 Feb to 10 Jun 2026 (everything before the June results call):", span('2026-02-19', '2026-06-10'))
p, c = dict(d)['2026-06-10'], dict(d)['2026-06-11']
print(f"June 11 results call: ${p:.2f} -> ${c:.2f} ({c/p-1:+.0%})")
print("11 Jun to 25 Nov 2026 (before the Bloomberg story):", span('2026-06-11', '2026-11-25'))
print("26 Nov to 4 Dec 2026:", span('2026-11-26', '2026-12-04'))
