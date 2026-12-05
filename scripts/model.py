# The two non-sale cases: no deal (the utility business alone) and access. Every assumption is a named variable.
# Fiscal years end March. The sale case, the odds and the fair value are in valuation.py.
from inputs import I
SH = (I['shares_outstanding'] + I['dilutive_securities']) / 1e6
R = 0.10                                    # cost of equity
INV = I['deliverable_inventory']            # 2,905m MHz-POPs from inventory_rebuild.py (management says ~3,000m)
# ---------- no deal: sell the remaining spectrum to utilities ----------
PRICE = 1.53     # $/MHz-POP, weighted utility price from FCC county data (deal_prices.py)
COST = 0.36      # $/MHz-POP licensed, FY22-FY26 clearing + license spend / MHz-POPs licensed (clearing_cost.py)
PACE = 76.0      # $m of contracts a year, Dec 2020 to Apr 2026 average (utility_pace.py)
OPEX0 = 38.0     # $m cash opex a year (H1 FY27 x2, ex stock comp and D&A)
NOL = I['federal_nol']   # federal NOL carryforwards, FY26 10-K
STEP = 10 / 6    # once 5x5 licenses can be granted, each county deal sells 10 MHz instead of 6
STEP_YEAR = 3    # from year 3 (FY30), allowing for OMB, the window and first grants
def no_deal(g=0.0, pace=PACE, price=PRICE, cost=COST, years=60, step=STEP):
    inv, vol, opex, pv, cum = INV, pace / price, OPEX0, 0.0, 0.0
    for t in range(1, years + 1):
        v = min(vol * (step if t >= STEP_YEAR else 1), inv); inv -= v
        pre = v * (price - cost) - opex; cum += pre
        tax = 0.21 * pre if (cum > NOL and pre > 0) else 0.0
        pv += (pre - tax) / (1 + R) ** t
        vol *= 1 + g; opex *= 1.03
        if inv <= 0: break
    return (pv + I['contracted_cash_remaining'] / (1 + R) + I['cash']) / SH, t
ND, yrs = no_deal()
# ---------- access ----------
LIGADO = 0.11    # $/MHz-POP all-in PV, access_comp.py
def access(scalar, years=2): return ND + (1 - I['tax_rate']) * LIGADO * scalar * INV / (1 + R) ** years / SH   # access payments are taxable income
ACC = access(1.9)

if __name__ == '__main__':
    print(f"NO DEAL base ($76m/yr of contracts, x10/6 from year 3 when 10 MHz deals start, no other growth; $1.53; cost $0.36): ${ND:.0f}/share, inventory gone in {yrs} years")
    print(f"   without the 10 MHz step-up: ${no_deal(step=1)[0]:.0f}")
    print(f"   2025-26 pace only ($19m/yr): ${no_deal(0.0, 19.1)[0]:.0f}   |   15% growth: ${no_deal(0.15)[0]:.0f}   |   cost $0.48 instead: ${no_deal(cost=0.48)[0]:.0f}")
    for g in (0.0, 0.05, 0.15):
        print("   growth", f"{g:.0%}:", "  ".join(f"${p:.2f}->${no_deal(g, price=p)[0]:.0f}" for p in (1.25, 1.53, 1.80)))
    for s in (1.0, 1.9, 3.0): print(f"ACCESS at {s}x the L-band price (${LIGADO*s:.2f}): ${access(s):.0f}/share")
    print(f"no deal with the 10-K exchange cost basis ($0.21/MHz-POP) instead of $0.36: ${no_deal(cost=0.21)[0]:.0f}")
