# What changed between April and December, and what each change is worth on my model.
# Each state sets: q = chance the 10 MHz license becomes usable; the year 10 MHz utility deals start; g = yearly growth in
# utility signings; the three sale steps (a buyer wants 900 MHz, a price is agreed, it closes in time); the sale price per
# MHz-POP; and the access weight. The judgement in each step is mine and is printed next to it.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import model as m, valuation as v
FULL, SIX = v.FULL, v.SIX
ACC_ADD = m.ACC - m.ND            # value of access payments on top of the no deal business, per share

def no_deal(q, step_year, g):
    m.STEP_YEAR = step_year
    with_step = m.no_deal(g)[0]
    m.STEP_YEAR = 3
    return q * with_step + (1 - q) * m.no_deal(g, step=1)[0]

def fair(s, after_tax=True):
    ps = s['want'] * s['agree'] * s['close']
    nd = no_deal(s['q'], s['step_year'], s['g'])
    sale = s['q'] * v.sale(s['price'], FULL, after_tax=after_tax) + (1 - s['q']) * v.sale(s['price'], SIX, after_tax=after_tax)
    acc = nd + s['q'] * ACC_ADD + (1 - s['q']) * ACC_ADD * 0.6
    pa = s['access']
    return ps * sale + pa * acc + (1 - ps - pa) * nd, ps, nd, sale

APRIL = dict(q=0.50, step_year=4, g=0.0, want=0.30, agree=0.50, close=0.50, price=1.00, access=0.15)
STEPS = [
    ("18 May: FCC test license for Lynk satellite direct-to-device in Anterix's band", dict(want=0.35, access=0.20)),
    ("Oct: Grain agrees to resell its 800 MHz to SpaceX at $1.72 per MHz-POP", dict(want=0.45, price=1.30)),
    ("Oct-Nov: 3GPP radio group endorses the draft 5 MHz n106 channel", dict(q=0.60, close=0.55)),
    ("2 Nov: OMB approves the 10 MHz application form", dict(q=0.70, step_year=3, close=0.60)),
    ("Checked: 40% of counties cleared holds by county count, not in big counties", dict(q=0.75, close=0.65)),
    ("27 Nov: Bloomberg reports Anterix in talks with 'all the right parties'", dict(want=0.50, agree=0.60)),
    ("Apr-Sep: no new utility agreements in the filings (growth assumption left unchanged)", dict()),
]
if __name__ == '__main__':
    s = dict(APRIL); fv, ps, nd, sale = fair(s)
    print(f"APRIL state: sale odds {ps:.1%}, no deal ${nd:.1f}, sale ${sale:.0f}; fair value ${fv:.1f} (before tax ${fair(s, False)[0]:.1f})")
    print(f"   stock 19 Feb-30 Apr: $34.44 to $48.32; 30 Apr close $48.32")
    prev = fv
    for name, ch in STEPS:
        s.update(ch); fv, ps, nd, sale = fair(s)
        print(f"   {fv - prev:+5.1f}  {name}  -> fair value ${fv:.1f} (sale odds {ps:.1%}, no deal ${nd:.1f})")
        prev = fv
    print(f"DECEMBER state: fair value ${fv:.1f} (before tax ${fair(s, False)[0]:.1f}); stock $115.06")
    print(f"   my model adds ${fv - fair(APRIL)[0]:.1f} a share from April; the stock added ${115.06 - 48.32:.2f} from 30 Apr")
    # the two main variables: utility signing growth and sale odds
    print("FAIR VALUE (after tax) by utility signing growth (rows) and sale odds (cols), December state otherwise:")
    for g in (0.0, 0.05, 0.10, 0.15):
        row = []
        for ps in (0.10, 0.20, 0.30, 0.45):
            t = dict(s, g=g); t['want'], t['agree'], t['close'] = ps, 1.0, 1.0
            row.append(f"${fair(t)[0]:.0f}")
        print(f"   growth {g:.0%}: " + "  ".join(row))
    # what $115.06 needs
    for g in (0.0, 0.05, 0.15):
        t = dict(s, g=g); lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2; t['want'], t['agree'], t['close'] = mid, 1.0, 1.0
            lo, hi = (mid, hi) if fair(t)[0] < 115.06 else (lo, mid)
        print(f"   at {g:.0%} growth, $115.06 needs sale odds of {mid:.0%}" if mid < 0.999 else f"   at {g:.0%} growth, no sale odds reach $115.06")
    for g in (0.0, 0.05, 0.15):
        t = dict(s, g=g, price=1.72); lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2; t['want'], t['agree'], t['close'] = mid, 1.0, 1.0
            lo, hi = (mid, hi) if fair(t)[0] < 115.06 else (lo, mid)
        print(f"   at {g:.0%} growth and Grain's $1.72, $115.06 needs sale odds of {mid:.0%}" if mid < 0.999 else f"   at {g:.0%} growth and $1.72, no sale odds reach $115.06")

# Calibrate to the market's own April price: what utility growth makes my April fair value equal the average close from
# the FCC order to 30 April ($39.54)? Then roll the same events forward with that growth held.
def calibrate(target=39.54):
    lo, hi = -0.10, 0.40
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if fair(dict(APRIL, g=mid))[0] < target else (lo, mid)
    return mid
if __name__ == '__main__':
    gc = calibrate()
    s = dict(APRIL, g=gc); a = fair(s)[0]
    print(f"CALIBRATED: utility growth of {gc:.1%} a year makes April fair value ${a:.1f}, the market's average from the order to 30 Apr")
    prev = a
    for name, ch in STEPS:
        s.update(ch); fv = fair(s)[0]; print(f"   {fv - prev:+5.1f}  {name}"); prev = fv
    print(f"   December fair value at {gc:.1%} growth: ${fv:.1f} after tax, ${fair(s, False)[0]:.1f} before tax")
    lo_, hi_ = [], []
    for ps in (0.15, 0.30):
        for p in (0.86, 1.72):
            for g in (0.0, gc):
                t = dict(s, g=g, price=p); t['want'], t['agree'], t['close'] = ps, 1.0, 1.0; lo_.append(fair(t)[0])
    print(f"   range, sale odds 15-30%, price $0.86-1.72, growth 0% to {gc:.0%}: ${min(lo_):.0f} to ${max(lo_):.0f}")
    t = dict(s); fvc = fair(t)[0]
    print(f"   12-month target, fair value rolled forward a year at 10%: ${fvc * 1.10:.0f}")
    # odds the price needs with cash in one year at Grain's price
    for g in (0.0, gc):
        t = dict(s, g=g, price=1.72); lo, hi = 0.0, 1.0
        def f1(ps):
            nd = no_deal(t['q'], t['step_year'], g)
            sale1 = t['q'] * v.sale(1.72, FULL, 1) + (1 - t['q']) * v.sale(1.72, SIX, 1)
            acc = nd + t['q'] * ACC_ADD + (1 - t['q']) * ACC_ADD * 0.6
            return ps * sale1 + t['access'] * acc + (1 - ps - t['access']) * nd
        for _ in range(60):
            mid = (lo + hi) / 2; lo, hi = (mid, hi) if f1(mid) < 115.06 else (lo, mid)
        print(f"   growth {g:.0%}: a Grain-priced sale with cash in a year needs {mid:.0%} odds to justify $115.06")

if __name__ == '__main__':
    D = dict(APRIL, g=gc)
    for _, ch in STEPS: D.update(ch)
    print(f"DECEMBER (calibrated): no deal ${no_deal(D['q'], D['step_year'], D['g']):.1f}; sale ${fair(D)[3]:.0f} after tax; sale odds {D['want']*D['agree']*D['close']:.1%}; q {D['q']:.0%}")
    print("TWO-WAY TABLE, fair value after tax: utility growth (rows) x sale odds (cols 10/20/30/45%)")
    for g in (0.0, 0.05, gc, 0.15):
        row = []
        for ps in (0.10, 0.20, 0.30, 0.45):
            t = dict(D, g=g); t['want'], t['agree'], t['close'] = ps, 1.0, 1.0; row.append(f"${fair(t)[0]:.0f}")
        print(f"   {g:.1%}: " + "  ".join(row))
    print("WHAT CHANGES MY NUMBER (from the calibrated December state):")
    EV = [("Today", {}),
          ("No FCC effective-date notice by 31 Mar 2027", dict(q=0.65, close=0.55)),
          ("FCC adopts its proposal that satellites can't meet build-out", dict(want=0.35)),
          ("No new utility agreement reported for the December quarter", dict(g=gc / 2)),
          ("3GPP approves the 5 MHz n106 channel (March plenary)", dict(q=0.85, close=0.70)),
          ("Anterix files 10 MHz applications in two of the ten largest counties", dict(q=0.85, close=0.70)),
          ("Anterix and AAR file an agreement on the ribbon channel", dict(q=0.90, close=0.75)),
          ("Utility signings run above $76m a year again", dict(g=0.15)),
          ("SpaceX and Anterix appear together in an FCC filing (ends the call)", dict(want=0.80)),
          ]
    for n, ch in EV:
        print(f"   {n}: ${fair(dict(D, **ch))[0]:.0f}")
    for p in (1.30, 1.72):
        sale1 = D['q'] * v.sale(p, FULL, 1) + (1 - D['q']) * v.sale(p, SIX, 1)
        print(f"   Signed sale at ${p:.2f}, closing in about a year: ${sale1:.0f} after tax (${D['q'] * v.sale(p, FULL, 1, after_tax=False) + (1 - D['q']) * v.sale(p, SIX, 1, after_tax=False):.0f} before)")
    print(f"   full 10 MHz certain, Grain's price, cash in a year: ${v.sale(1.72, FULL, 1):.0f} after tax, ${v.sale(1.72, FULL, 1, after_tax=False):.0f} before")
    fvD = fair(D)[0]; T = fvD * 1.10
    print(f"RATING RULE: 12-month target ${T:.0f}; Sell above ${T*1.25:.0f} (25% over target), Hold ${T*0.75:.0f} to ${T*1.25:.0f}, Buy below ${T*0.75:.0f}")
    print(f"PAYOFF from $115.06: to target {T/115.06-1:+.0%}; to the low end of the range {min(lo_)/115.06-1:+.0%}; signed sale at $1.72 with full 10 MHz {v.sale(1.72, FULL, 1)/115.06-1:+.0%} after tax, {v.sale(1.72, FULL, 1, after_tax=False)/115.06-1:+.0%} before")
    print(f"WHAT $115.06 IMPLIES: with my sale odds, the no-sale outcomes would have to be worth about ${(115.06 - D['want']*D['agree']*D['close']*fair(D)[3])/(1-D['want']*D['agree']*D['close']):.0f}")

if __name__ == '__main__':
    nd = no_deal(D['q'], D['step_year'], D['g'])
    print(f"December access value ${nd + D['q'] * ACC_ADD + (1 - D['q']) * ACC_ADD * 0.6:.1f}; no deal at 0% growth ${no_deal(D['q'], 3, 0.0):.1f}, at 15% ${no_deal(D['q'], 3, 0.15):.1f}")
    for r in (0.12, 0.15):
        m.R, v.R = r, r
        ACC_ADD_r = (1 - v.I['tax_rate']) * m.LIGADO * 1.9 * m.INV / (1 + r) ** 2 / m.SH
        gcr = gc
        nd_r = no_deal(D['q'], D['step_year'], gcr)
        sale_r = D['q'] * v.sale(D['price'], FULL) + (1 - D['q']) * v.sale(D['price'], SIX)
        acc_r = nd_r + D['q'] * ACC_ADD_r + (1 - D['q']) * ACC_ADD_r * 0.6
        ps = D['want'] * D['agree'] * D['close']
        print(f"cost of equity {r:.0%}: fair value ${ps * sale_r + D['access'] * acc_r + (1 - ps - D['access']) * nd_r:.1f} (growth held at {gcr:.1%})")
    m.R, v.R = 0.10, 0.10
