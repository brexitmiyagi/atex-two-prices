# What each utility actually paid per MHz-POP, using the counties the FCC shows it holding (or leasing) and 6 MHz.
import os, csv
from inputs import DATA
pop = {r['fips']: int(r['pop_2020_base']) for r in csv.DictReader(open(os.path.join(DATA, 'census_county_pop_2020.csv')))}
lic = [r for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_broadband_licenses.csv'))) if r['status'] == 'A']
deals = {'Xcel Energy (lease, 20y)': (['Xcel'], 80.0), 'Oncor (sale)': (['Oncor'], 102.5), 'Evergy (lease)': (['Evergy'], 30.2),
         'Ameren (lease, 30y)': (['Union Electric', 'Ameren'], 47.7), 'TECO (lease)': (['TAMPA'], 34.5),
         'SDG&E (sale, 2 of 3 counties delivered)': (['San Diego'], 50.0), 'LCRA (sale, first agreement)': (['Lower Colorado'], 30.0)}
tv = tm = 0
for k, (keys, v) in deals.items():
    cs = {r['market'][1:] for r in lic if any(x in r['licensee'] for x in keys)}
    mp = sum(pop[c] for c in cs) * 6 / 1e6
    tv += v; tm += mp
    print(f"{k}: {len(cs)} counties, {mp:.1f}m MHz-POPs, ${v}m -> ${v/mp:.2f}")
print(f"weighted average ${tv/tm:.2f} per MHz-POP (company says ~$1.40)")
