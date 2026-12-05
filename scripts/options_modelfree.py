# The options cross-check with no fitted curve. Everything comes straight from listed strikes (4 Dec 2026 close).
#   Chance of finishing above K: a call spread around K, (C(K1) - C(K2)) / (K2 - K1), divided by the discount factor.
#   Bounds: buy the spread at the asks and sell at the bids for the widest case, the other way round for the narrowest.
#   Average price in the outcomes below K: from the put at K, E[S | S < K] = K - P(K) / (df x Prob(S < K)).
# Risk-neutral, not real-world. The bid-ask spreads on ATEX options are wide, which is why the bounds are wide.
import os, csv, math, datetime
from inputs import DATA, I
S, r = I['price_2026_12_04'], 0.04
asof = datetime.date(2026, 12, 4)
q = {}
for x in csv.DictReader(open(os.path.join(DATA, 'atex_options_close_2026-12-04.csv'))):
    f = lambda k: float(x[k]) if x[k] else None
    q[(x['expiry'], float(x['strike']))] = (f('call_bid'), f('call_ask'), f('put_bid'), f('put_ask'))
for exp in ('2027-05-21', '2027-12-17'):
    T = (datetime.date.fromisoformat(exp) - asof).days / 365; df = math.exp(-r * T)
    print(f"{exp} (T={T:.2f}y)")
    for k1, k2 in ((145, 155), (140, 160)):
        cb1, ca1 = q[(exp, k1)][:2]; cb2, ca2 = q[(exp, k2)][:2]
        mid = ((cb1 + ca1) / 2 - (cb2 + ca2) / 2) / (k2 - k1) / df
        lo = max((cb1 - ca2) / (k2 - k1) / df, 0); hi = (ca1 - cb2) / (k2 - k1) / df
        print(f"   above $150 from the ${k1}/${k2} call spread: {mid:.0%} at mids, {lo:.0%} to {hi:.0%} across the bid-ask")
    pb, pa = q[(exp, 150.0)][2:]
    for name, p_hi, put in (('mids', None, (pb + pa) / 2),):
        cb1, ca1 = q[(exp, 140.0)][:2]; cb2, ca2 = q[(exp, 160.0)][:2]
        above = ((cb1 + ca1) / 2 - (cb2 + ca2) / 2) / 20 / df
        below_avg = 150 - put / (df * (1 - above))
        print(f"   average price in the outcomes below $150 (put at mid ${put:.2f}): ${below_avg:.0f}")
        for pp, ab in ((pb, 0.15), (pa, 0.30)):
            print(f"      with the put at ${pp:.2f} and {ab:.0%} above $150: ${150 - pp / (df * (1 - ab)):.0f}")
    c, p = q[(exp, 115.0)][:2], q[(exp, 115.0)][2:]
    print(f"   put-call parity check at $115: C - P at mids {((c[0]+c[1]) - (p[0]+p[1]))/2:.2f} vs df x (F - K) {df*(S*math.exp(r*T) - 115):.2f}")
