# What a satellite sale at Grain's price would be worth per share, and the odds today's price needs.
from inputs import I
mp = I['grain_mhz'] * I['us_pop_2020']; px = I['spacex_grain_reported'] / mp
gross = I['mhzpop_available'] * px
awp = I['fcc_inventory_share'] * I['mhzpop_available'] * I['anti_windfall_cap']  # upper bound, 10-K says the average is lower
clearing = 250  # my assumption, management won't give a number
years, r = 2, 0.10
sh = (I['shares_outstanding'] + I['dilutive_securities']) / 1e6
net = (gross - awp - clearing) / (1 + r) ** years + I['cash']
deal = net / sh
nodeal = I['price_2025_12_31'] * 10 / 6
print(f"gross ${gross:,.0f}m at ${px:.2f}; Treasury payments up to ${awp:,.0f}m; clearing ${clearing}m; {years} years at {r:.0%}")
print(f"deal value ${net:,.0f}m = ${deal:.0f} a share on {sh:.2f}m diluted shares; no-deal ${nodeal:.0f}")
p = (I['price_2026_12_04'] - nodeal) / (deal - nodeal)
print(f"odds of the deal the ${I['price_2026_12_04']} price needs: {p:.0%}")
for q in (0.25, 0.30, 0.35, 0.40, 0.45):
    print(f"   at {q:.0%}: ${q*deal+(1-q)*nodeal:.0f}")
for c2 in (0, 250, 500):
    d2 = ((gross - awp - c2) / (1 + r) ** years + I['cash']) / sh
    print(f"   clearing ${c2}m: deal ${d2:.0f}, needed odds {(I['price_2026_12_04']-nodeal)/(d2-nodeal):.0%}")

# Same model run at the terrestrial price T-Mobile accepted, and solved for the sale price $115.06 assumes.
def per_share(price):
    return ((I['mhzpop_available'] * price - awp - clearing) / (1 + r) ** years + I['cash']) / sh
tp = I['tmus_grain_total'] / mp
print(f"at the T-Mobile/Grain price ${tp:.2f}: ${per_share(tp):.0f} a share")
lo, hi = 0.0, 3.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if per_share(mid) < I['price_2026_12_04'] else (lo, mid)
print(f"sale price that justifies ${I['price_2026_12_04']} with certainty: ${lo:.2f} per MHz-POP ({lo/tp-1:+.0%} vs T-Mobile/Grain)")
print(f"SpaceX/EchoStar mid-band: ${I['spacex_echostar_total']/(I['spacex_echostar_mhz']*I['us_pop_2020']):.2f} per MHz-POP")
for y in (2, 3, 4):
    d = ((gross - awp - clearing) / (1 + r) ** y + I['cash']) / sh
    print(f"cash arrives in {y} years: deal ${d:.0f}, odds $115.06 needs {(I['price_2026_12_04']-nodeal)/(d-nodeal):.0%}")
