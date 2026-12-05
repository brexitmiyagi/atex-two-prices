# The valuation in the post. Three cases, one set of odds, everything on the same 2,905m MHz-POP inventory,
# and tax on both sides (the no deal case in model.py is taxed too).
from inputs import I
import model as m   # no_deal() and access(), on the same inventory and NOL
SH, R, ND, ACC = m.SH, m.R, m.ND, m.ACC
PX = I['price_2026_12_04']
FULL = I['deliverable_inventory']     # 2,905m MHz-POPs at 10 MHz
SIX = FULL * 0.6                       # the same counties at 6 MHz
AWP = lambda inv: I['fcc_inventory_share'] * inv * I['anti_windfall_cap']   # anti-windfall payments to the Treasury
# Tax basis: book value of the licenses less the deferred tax liability grossed up at 21% (FY26 10-K, Q2 FY27 10-Q).
BASIS = I['intangibles_book'] - I['dtl_intangibles'] / I['tax_rate']

def tax(price, inv, clearing=250):
    # A spectrum sale is taxable. Federal NOLs offset up to 80% of the gain. State tax ignored.
    gain = inv * price - AWP(inv) - clearing - BASIS
    used = min(I['federal_nol'], 0.8 * max(gain, 0))
    return max(gain - used, 0) * I['tax_rate']

def sale(price, inv, years=3, clearing=250, after_tax=True):
    net = inv * price - AWP(inv) - clearing - (tax(price, inv, clearing) if after_tax else 0)
    return (net / (1 + R) ** years + I['cash']) / SH

PA = 0.20   # access weight. Cut from 35% in Dec 2026: SpaceX buys spectrum (EchoStar, Grain) and the one access deal (AST-Ligado) came from a seller in Chapter 11
def need(price, years, pa=PA, after_tax=True):
    # chance of a full sale that the share price implies, with access held at pa and the rest no deal
    return (PX - pa * ACC - (1 - pa) * ND) / (sale(price, FULL, years, after_tax=after_tax) - ND)

print(f"tax basis estimate ${BASIS:.0f}m; federal NOL ${I['federal_nol']:.0f}m")
print(f"no deal ${ND:.0f}; access ${ACC:.0f} (both on {FULL:,.0f}m)")
print("ANCHOR: the 6 MHz Anterix can build under rules in force, sold today at Grain's $1.72:")
print(f"   before tax ${sale(1.72, SIX, 0, after_tax=False):.0f}; after tax ${sale(1.72, SIX, 0):.0f} (tax ${tax(1.72, SIX):.0f}m, ${tax(1.72, SIX)/SH:.0f}/share)")
SALE = sale(1.30, FULL)
print(f"SALE case $1.30, 10 MHz, 3 years: before tax ${sale(1.30, FULL, after_tax=False):.0f}; after tax ${SALE:.0f} (tax ${tax(1.30, FULL)/SH:.0f}/share)")
print(f"   at 6 MHz: before tax ${sale(1.30, SIX, after_tax=False):.0f}; after tax ${sale(1.30, SIX):.0f}")
print(f"   at Grain's $1.72, 10 MHz, 3 years: before tax ${sale(1.72, FULL, after_tax=False):.0f}; after tax ${sale(1.72, FULL):.0f}")
P = (0.20, PA, round(0.80 - PA, 2))
FV = P[0]*SALE + P[1]*ACC + P[2]*ND
print(f"FAIR VALUE central (sale/access/no deal {P}): ${FV:.0f}   (before tax on the sale: ${P[0]*sale(1.30, FULL, after_tax=False) + P[1]*ACC + P[2]*ND:.0f})")
for ps in (0.15, 0.20, 0.30):
    print(f"   sale odds {ps:.0%}: ${ps*SALE + PA*ACC + (1-PA-ps)*ND:.0f}")
for pa in (0.10, 0.35):
    print(f"   access weight {pa:.0%}: ${0.20*SALE + pa*ACC + (0.80-pa)*ND:.0f}")
GO, GP = (0.10, 0.15, 0.20, 0.30, 0.45, 0.60), (0.86, 1.10, 1.30, 1.72)
print(f"GRID fair value, after tax, by sale odds (rows) and sale price (cols), access {PA:.0%}, rest no deal:")
for ps in GO:
    print(f"   {ps:.0%}: " + "  ".join(f"${ps*sale(p, FULL) + PA*ACC + (1-PA-ps)*ND:.0f}" for p in GP))
lo = min(ps*sale(p, FULL) + PA*ACC + (1-PA-ps)*ND for ps in (0.15,) for p in GP)
hi = max(ps*sale(p, FULL) + PA*ACC + (1-PA-ps)*ND for ps in (0.30,) for p in GP)
print(f"RANGE (sale odds 15-30% x price $0.86-1.72): ${lo:.0f} to ${hi:.0f}")
lo_p = min(0.15*sale(p, FULL, after_tax=False) + PA*ACC + (0.85-PA)*ND for p in GP)
hi_p = max(0.30*sale(p, FULL, after_tax=False) + PA*ACC + (0.70-PA)*ND for p in GP)
print(f"RANGE before tax on the sale: ${lo_p:.0f} to ${hi_p:.0f}")
print("ODDS $115.06 needs, by price (rows) and years to cash (1/2/3), after tax [before tax]:")
for p in (1.30, 1.72, 2.20):
    print(f"   ${p:.2f}: " + "  ".join(f"{y}y {need(p, y):.0%} [{need(p, y, after_tax=False):.0%}]" for y in (1, 2, 3)))
# The headline odds barely depend on the no deal value, because it sits on both sides of the sum.
for nd in (0, 23, 40, 55, 70):
    n = lambda at: (PX - PA*ACC - (1-PA)*nd) / (sale(1.72, FULL, 1, after_tax=at) - nd)
    print(f"   no deal at ${nd}: a $1.72 sale with cash in 1 year needs {n(True):.0%} after tax [{n(False):.0%} before]")
print(f"   a $1.72 sale with cash in 1 year is worth ${sale(1.72, FULL, 1):.0f} after tax, ${sale(1.72, FULL, 1, after_tax=False):.0f} before")
for nd in (10, 23, 40, 55):
    print(f"   no deal at ${nd}: a $1.72 sale in 3 years needs {(PX - PA*ACC - (1-PA)*nd) / (sale(1.72, FULL) - nd):.0%}")
# The sale odds, broken into steps. Each step is my judgement; the point is that each can be argued with on its own.
STEPS = [("a satellite buyer wants 900 MHz at all (SpaceX's own filings point at NextNav's band)", 0.40, 0.50, 0.65),
         ("buyer and Anterix's board agree a price", 0.50, 0.60, 0.70),
         ("it closes in the window, past the FCC, the railroads and the phone standard", 0.60, 0.65, 0.70)]
lo_s = hi_s = mid_s = 1.0
for n, a, b, c in STEPS:
    print(f"   step: {n}: {a:.0%} / {b:.0%} / {c:.0%}"); lo_s *= a; mid_s *= b; hi_s *= c
print(f"SALE ODDS from the steps: low {lo_s:.0%}, central {mid_s:.0%}, high {hi_s:.0%}")
