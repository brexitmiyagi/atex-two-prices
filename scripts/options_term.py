# ATM implied vol by expiry, and the forward vol between expiries: where the market expects the move.
import os, csv, math, datetime
from statistics import NormalDist
from inputs import DATA, I
N = NormalDist().cdf
S, r = I['price_2026_12_04'], 0.04
asof = datetime.date(2026, 12, 4)
rows = list(csv.DictReader(open(os.path.join(DATA, 'atex_options_close_2026-12-04.csv'))))
def bs(F, K, s, T, df):
    d1 = (math.log(F/K) + 0.5*s*s*T)/(s*math.sqrt(T)); return df*(F*N(d1) - K*N(d1 - s*math.sqrt(T)))
def iv(p, F, K, T, df):
    lo, hi = 0.01, 5.0
    for _ in range(80):
        m = (lo + hi)/2
        if bs(F, K, m, T, df) > p: hi = m
        else: lo = m
    return m
out = []
for e in sorted({r['expiry'] for r in rows}):
    T = (datetime.date.fromisoformat(e) - asof).days / 365; F, df = S*math.exp(r*T), math.exp(-r*T)
    ivs = []
    for K in (110.0, 115.0, 120.0):
        q = [x for x in rows if x['expiry'] == e and float(x['strike']) == K]
        if q and q[0]['call_bid'] and q[0]['call_ask']:
            ivs.append(iv((float(q[0]['call_bid'])+float(q[0]['call_ask']))/2, F, K, T, df))
    if ivs: out.append((e, T, sum(ivs)/len(ivs)))
prev = None
for e, T, v in out:
    fwd = ''
    if prev:
        pT, pv = prev; var = (v*v*T - pv*pv*pT)/(T - pT)
        fwd = f", forward vol from previous expiry {math.sqrt(var):.0%}" if var > 0 else ", forward variance negative"
    print(f"{e}: ATM vol {v:.0%} (T={T:.2f}y){fwd}")
    prev = (T, v)
