# The company's own mark on its broadband licenses. When Anterix swaps narrowband for a broadband license it books
# the new license at "fair value" (lower of 600 MHz auction pricing or estimated contract price). Dividing by the
# MHz-POPs of the counties first licensed that fiscal year (FCC ULS, 6 MHz) gives the mark per MHz-POP.
import os, csv, collections
from inputs import DATA, rows, I
pop = {r['fips']: int(r['pop_2020_base']) for r in csv.DictReader(open(os.path.join(DATA, 'census_county_pop_2020.csv')))}
lic = [r for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_broadband_licenses.csv'))) if r['status'] == 'A' and not r['call'].startswith('L')]
first = {}
for r in lic:
    m, d, y = r['grant'].split('/'); k = (int(y), int(m), int(d)); f = r['market'][1:]
    if f not in first or k < first[f]: first[f] = k
c = collections.defaultdict(lambda: [0, 0])
for f, (y, m, d) in first.items(): fy = f"FY{(y + 1 if m >= 4 else y) % 100}"; c[fy][0] += 1; c[fy][1] += pop[f] * 6 / 1e6
for r in rows('exchange_marks.csv'):
    n, mp = c[r['fiscal_year']]
    print(f"{r['fiscal_year']}: 10-K says {r['counties_exchanged']} counties, FCC file shows {n}; {mp:.1f}m MHz-POPs; booked ${r['broadband_licenses_recorded_usd_m']}m = ${float(r['broadband_licenses_recorded_usd_m'])/mp:.2f}/MHz-POP; relinquished narrowband carried at ${float(r['narrowband_carrying_value_disposed_usd_m'])/mp:.2f}/MHz-POP")
ev = I['price_2026_12_04'] * I['shares_outstanding'] / 1e6 - I['cash']
print(f"for comparison: EV/MHz-POP today ${ev/I['mhzpop_available']:.2f}; Grain to SpaceX ${I['spacex_grain_reported']/(I['grain_mhz']*I['us_pop_2020']):.2f}")
