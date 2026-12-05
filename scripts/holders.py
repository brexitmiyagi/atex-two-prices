# Who owns ATEX and who is short (13D/13G filings; Nasdaq/FINRA short interest).
import os, csv
from inputs import DATA, I
h = list(csv.DictReader(open(os.path.join(DATA, 'holders.csv'))))
so = I['shares_outstanding']
tot = sum(int(r['shares']) for r in h)
for r in h: print(f"   {r['holder']}: {int(r['shares']):,} ({int(r['shares'])/so:.1%} of {so/1e6:.2f}m shares)")
print(f"five largest holders: {tot/so:.1%}; everything else: {(so-tot)/1e6:.1f}m shares")
s = list(csv.DictReader(open(os.path.join(DATA, 'short_interest.csv'))))
last = s[-1]; float_ex_owl = so - 5411776
print(f"short interest {int(last['short_interest']):,} on {last['settlement_date']}: {int(last['short_interest'])/so:.1%} of shares, {int(last['short_interest'])/float_ex_owl:.1%} of shares ex Owl Creek, {last['days_to_cover']} days to cover")
print(f"range since May: {min(int(x['short_interest']) for x in s):,} to {max(int(x['short_interest']) for x in s):,}")
