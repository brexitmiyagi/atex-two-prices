# 12-month price target: the probability-weighted value of the stock in December 2027, across what could have
# happened by then. Each state's value uses the same model as valuation.py; the state odds are my judgement and are
# set so that the sale and access odds over the whole horizon stay at the 20% and 35% used for fair value.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import valuation as v
ND, ACC, FULL, R = v.ND, v.ACC, v.FULL, v.R
# values a year from now: today's no deal and access values rolled forward a year at the 10% cost of equity
ND1, ACC1 = ND * (1 + R), ACC * (1 + R)
later = lambda ps, pa: ps * v.sale(1.30, FULL, 2) + pa * ACC1 + (1 - ps - pa) * ND1   # nothing signed yet, odds still open, cash 2 years out
STATES = [  # (state by December 2027, probability, value then)
    ("sale signed at $1.30, cash a year later",                       0.08, v.sale(1.30, FULL, 1)),
    ("access deal signed",                                           0.15, ACC1),
    ("nothing signed, 10 MHz licenses issued and 5 MHz channel approved", 0.35, later(0.30, 0.25)),
    ("nothing signed, 10 MHz still stuck",                           0.42, later(0.08, 0.20)),
]
assert abs(sum(p for _, p, _ in STATES) - 1) < 1e-9
for n, p, x in STATES: print(f"   {p:.0%}  {n}: ${x:.0f}")
PT = sum(p * x for _, p, x in STATES)
print(f"12-MONTH PRICE TARGET (probability-weighted value in Dec 2027): ${PT:.0f}")
print(f"same with every sale before tax: ${sum(p * (v.sale(1.30, FULL, 1, after_tax=False) if 'sale signed' in n else (x if 'access' in n else x + {'issued': 0.30, 'stuck': 0.08}[[k for k in ('issued', 'stuck') if k in n][0]] * (v.sale(1.30, FULL, 2, after_tax=False) - v.sale(1.30, FULL, 2)))) for n, p, x in STATES):.0f}")
print(f"stated rule: Sell above ${60}, the top of my after-tax range; Hold from $34 to $60; I'd only look at a Buy below $34")
