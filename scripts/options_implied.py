# What ATEX's own options say about the odds. Fit a quadratic smile to out-of-the-money mid prices (4 Dec 2026 close),
# then read the risk-neutral probability of finishing above each price from the slope of the call curve.
# Risk-neutral, not real-world: it includes whatever premium sellers charge for tail risk. Wide bid-ask spreads.
import os, csv, math
import numpy as np
from statistics import NormalDist
from inputs import DATA, I
N = NormalDist().cdf
S, r = I['price_2026_12_04'], 0.04
rows = list(csv.DictReader(open(os.path.join(DATA, 'atex_options_close_2026-12-04.csv'))))
def bs(F, K, s, T, df, call):
    d1 = (math.log(F/K) + 0.5*s*s*T) / (s*math.sqrt(T)); d2 = d1 - s*math.sqrt(T)
    c = df*(F*N(d1) - K*N(d2)); return c if call else c - df*(F - K)
def iv(p, F, K, T, df, call):
    lo, hi = 0.01, 5.0
    if p <= bs(F, K, lo, T, df, call): return None
    for _ in range(80):
        m = (lo + hi)/2
        if bs(F, K, m, T, df, call) > p: hi = m
        else: lo = m
    return m
for exp, T in (('2027-05-21', 0.46), ('2027-12-17', 1.03)):
    F, df = S*math.exp(r*T), math.exp(-r*T); x, y = [], []
    for q in rows:
        if q['expiry'] != exp: continue
        K = float(q['strike'])
        if K < F and q['put_bid'] and q['put_ask']: v = iv((float(q['put_bid'])+float(q['put_ask']))/2, F, K, T, df, False)
        elif K >= F and q['call_bid'] and q['call_ask']: v = iv((float(q['call_bid'])+float(q['call_ask']))/2, F, K, T, df, True)
        else: v = None
        if v: x.append(math.log(K/F)); y.append(v)
    c = np.polyfit(x, y, 2); sm = lambda K: float(np.polyval(c, math.log(K/F)))
    call = lambda K: bs(F, K, sm(K), T, df, True)
    p = {K: -(call(K+0.5) - call(K-0.5))/df for K in (58, 75, 90, 115, 150, 165, 173)}
    print(f"{exp}: ATM implied vol {sm(F):.0%}; P(above $58) {p[58]:.0%}, $75 {p[75]:.0%}, $90 {p[90]:.0%}, $115 {p[115]:.0%}, $150 {p[150]:.0%}, $165 {p[165]:.0%}, $173 {p[173]:.0%}")
