# Was the late-November move driven by options positioning? Call open interest by expiry from Nasdaq's option chain
# (4 Dec 2026 close), in shares, against shares outstanding.
import os, csv
from inputs import DATA, I
rows = list(csv.DictReader(open(os.path.join(DATA, 'atex_option_open_interest_2026-12-04.csv'))))
sh = I['shares_outstanding']
for e in dict.fromkeys(r['expiry'] for r in rows):
    x = [r for r in rows if r['expiry'] == e]
    c = sum(int(r['call_open_interest']) for r in x); band = sum(int(r['call_open_interest']) for r in x if 120 <= float(r['strike']) <= 135)
    print(f"{e}: call open interest {c:,} contracts = {c*100/sh:.1%} of shares; at $120-135 {band:,} contracts = {band*100/sh:.1%}")
