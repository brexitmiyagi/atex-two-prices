# What the market says Anterix is worth if no sale comes. Two ways in.
# 1. From ATEX's own options (4 Dec 2026 close): the risk-neutral distribution for each expiry, split at $150,
#    about where a signed sale at Grain's price would put the stock ($149 after tax, $183 before, valuation.py).
# 2. From the share price: take the sale odds and the value of a sale, and solve for what the rest must be worth.
# Risk-neutral, not real-world, and the option spreads are wide. Treat it as a cross-check, not a measurement.
import os, csv, math, io, contextlib
import numpy as np
from statistics import NormalDist
from inputs import DATA, I
with contextlib.redirect_stdout(io.StringIO()):
    import valuation as v
N = NormalDist().cdf
S, r, CUT = I['price_2026_12_04'], 0.04, 150.0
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
MINE = (v.PA*v.ACC + (0.80 - v.PA)*v.ND) / 0.80     # my value of the no-sale outcomes, access and no deal weighted as in the post
for exp, T in (('2027-05-21', 0.46), ('2027-12-17', 1.03)):
    F, df = S*math.exp(r*T), math.exp(-r*T); x, y = [], []
    for q in rows:
        if q['expiry'] != exp: continue
        K = float(q['strike'])
        if K < F and q['put_bid'] and q['put_ask']: s_ = iv((float(q['put_bid'])+float(q['put_ask']))/2, F, K, T, df, False)
        elif K >= F and q['call_bid'] and q['call_ask']: s_ = iv((float(q['call_bid'])+float(q['call_ask']))/2, F, K, T, df, True)
        else: s_ = None
        if s_: x.append(math.log(K/F)); y.append(s_)
    c = np.polyfit(x, y, 2); sm = lambda K: max(float(np.polyval(c, math.log(K/F))), 0.05)
    call = lambda K: bs(F, K, sm(K), T, df, True)
    ks = np.arange(1.0, 600.0, 0.5); h = 0.5
    dens = np.array([(call(k+h) - 2*call(k) + call(k-h)) / (h*h) / df for k in ks]); dens = np.clip(dens, 0, None); dens /= dens.sum()
    lo = ks < CUT
    p_hi = dens[~lo].sum(); m_lo = (ks[lo]*dens[lo]).sum()/dens[lo].sum(); m_hi = (ks[~lo]*dens[~lo]).sum()/dens[~lo].sum()
    p58 = dens[ks < 58].sum()
    print(f"{exp}: P(above ${CUT:.0f}) {p_hi:.0%}; average price below ${CUT:.0f} ${m_lo:.0f}, above ${m_hi:.0f}; P(below $58) {p58:.0%}")
print(f"my value of the no-sale outcomes (access and no deal, weighted as in valuation.py): ${MINE:.0f}")
print("what $115.06 says the no-sale outcomes are worth, by sale odds and value of a signed sale:")
for ps in (0.15, 0.20, 0.25, 0.30):
    print(f"   sale odds {ps:.0%}: " + "  ".join(f"sale ${sv:.0f} -> ${(S - ps*sv)/(1-ps):.0f}" for sv in (v.sale(1.72, v.FULL, 1), v.sale(1.72, v.FULL, 1, after_tax=False))))
print(f"before the Bloomberg story (25 Nov) ${I['price_2026_11_25']:.2f}; end of 2025 ${I['price_2025_12_31']:.2f}")
# The options' "below $150" outcomes include a stock with no sale yet that could still get one later. On my numbers,
# with nothing signed by December 2027 and the sale odds still open, the stock is worth:
for ps in (0.10, 0.15, 0.20):
    print(f"   nothing signed by Dec 2027, sale odds still {ps:.0%} (cash 2 years out): ${ps*v.sale(1.30, v.FULL, 2) + v.PA*v.ACC + (1 - v.PA - ps)*v.ND:.0f}")
