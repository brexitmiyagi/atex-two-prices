# The utility business on its own: contract value signed since Dec 2020 against what the company spends.
from inputs import I, rows
c = rows('contracts.csv'); tot = sum(float(r['total_usd_m']) for r in c)
yrs = (2026 + 4/12) - (2020 + 12/12 - 1/12)  # Dec 2020 to Apr 2026
print(f"{len(c)} agreements, ${tot:.1f}m total, over {yrs:.2f} years = ${tot/yrs:.0f}m a year")
cash_opex = 2 * (I['h1_opex'] - I['h1_stock_comp'] - I['h1_da']); clearing = 2 * I['h1_clearing']
print(f"run-rate cash opex ${cash_opex:.0f}m + clearing ${clearing:.0f}m = ${cash_opex+clearing:.0f}m a year")
yrs_left = I['mhzpop_available'] * I['utility_avg_price'] / (tot/yrs)
print(f"3bn MHz-POPs at ${I['utility_avg_price']} = ${I['mhzpop_available']*I['utility_avg_price']/1000:.1f}bn, or {yrs_left:.0f} years at the utility pace")
print(f"end-2025 price ${I['price_2025_12_31']} for a 6 MHz utility story, scaled to 10 MHz: ${I['price_2025_12_31']*10/6:.2f}")
# runway: cash plus what's still due under signed contracts, against cash opex plus clearing
burn = cash_opex + clearing
have = I['cash'] + I['contracted_cash_remaining']
print(f"cash ${I['cash']:.0f}m + still due ${I['contracted_cash_remaining']:.0f}m = ${have:.0f}m; at ${burn:.0f}m a year that's {have/burn:.1f} years with no new contracts, {have/(burn-19.1):.1f} years at the 2025-26 signing pace")
