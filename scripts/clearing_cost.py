# Clearing and license cost per MHz-POP actually licensed, fiscal year by fiscal year (FY ends March).
# Spend: cash paid for intangible assets (retuning, swaps, acquiring channels, Treasury payments) from the cash flow statement.
# Delivered: people in counties whose first 3x3 broadband license was granted that fiscal year (FCC ULS) x 6 MHz.
import os, csv, collections
from inputs import DATA, rows
pop = {r['fips']: int(r['pop_2020_base']) for r in csv.DictReader(open(os.path.join(DATA, 'census_county_pop_2020.csv')))}
lic = [r for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_broadband_licenses.csv'))) if r['status'] == 'A']
first = {}
for r in lic:
    m, d, y = r['grant'].split('/'); key = (int(y), int(m))
    f = r['market'][1:]
    if f not in first or key < first[f]: first[f] = key
def fy(y, m): return f"FY{(y + 1 if m >= 4 else y) % 100}"
deliv = collections.defaultdict(float)
for f, (y, m) in first.items(): deliv[fy(y, m)] += pop[f] * 6 / 1e6
spend = {r['fiscal_year']: float(r['payments_to_acquire_intangibles_usd_m']) for r in rows('clearing_spend.csv')}
ts = td = 0
for k in ('FY22', 'FY23', 'FY24', 'FY25', 'FY26'):
    s, d = spend[k], deliv.get(k, 0); ts += s; td += d
    print(f"{k}: spent ${s:.1f}m, licensed {d:.0f}m MHz-POPs" + (f", ${s/d:.2f} per MHz-POP" if d else ""))
print(f"FY22-FY26 total: ${ts:.1f}m over {td:.0f}m MHz-POPs = ${ts/td:.2f} per MHz-POP")
print(f"FY27 so far (to Nov 2026 file): licensed {deliv.get('FY27',0):.0f}m MHz-POPs; H1 spend ${spend['H1FY27']}m")
# contract signings by calendar year
sig = collections.defaultdict(float)
for r in rows('contracts.csv'): sig[r['date'][:4]] += float(r['total_usd_m'])
print("contract value signed by year ($m):", dict(sorted(sig.items())))
