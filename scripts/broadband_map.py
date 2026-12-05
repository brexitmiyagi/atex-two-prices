# Who holds 900 MHz broadband today, from the FCC's own license database (ULS weekly market file, 29 Nov 2026).
# Radio service code BS = 900 MHz broadband. Each license is one county. Call signs starting with L are spectrum leases.
import os, csv, collections
from inputs import DATA
pop = {r['fips']: int(r['pop_2020_base']) for r in csv.DictReader(open(os.path.join(DATA, 'census_county_pop_2020.csv')))}
name = {r['fips']: r['county'] for r in csv.DictReader(open(os.path.join(DATA, 'census_county_pop_2020.csv')))}
lic = [r for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_broadband_licenses.csv'))) if r['status'] == 'A']
us = sum(pop.values())
print(f"active 900 MHz broadband licenses and leases: {len(lic)}")
print(f"by bandwidth (MHz, both directions): {dict(collections.Counter(round(float(r['mhz'])/2) for r in lic))}  <- 6 = 3x3, 10 would be 5x5")
held = collections.defaultdict(set)
for r in lic:
    held[r['market'][1:]].add('Anterix' if 'PDV' in r['licensee'] else ('lease' if r['call'].startswith('L') else 'utility'))
cnt = len(held); p = sum(pop[f] for f in held)
print(f"counties with a broadband license: {cnt} of {len(pop)} ({cnt/len(pop):.1%}), {p/1e6:.1f}m people ({p/us:.1%} of the US)")
groups = collections.defaultdict(list)
for f, s in held.items():
    k = 'sold to a utility' if 'Anterix' not in s else ('Anterix, leased to a utility' if 'lease' in s else 'Anterix, unencumbered')
    groups[k].append(f)
for k, fs in groups.items():
    q = sum(pop[f] for f in fs); print(f"   {k}: {len(fs)} counties, {q/1e6:.1f}m people ({q/us:.1%})")
print(f"   no broadband license: {len(pop)-cnt} counties, {(us-p)/1e6:.1f}m people ({(us-p)/us:.1%})")
top = sorted(pop, key=lambda f: -pop[f])[:10]
print("ten largest counties:")
for f in top: print(f"   {name[f]}: {'licensed' if f in held else 'no broadband license'}")
yrs = collections.defaultdict(int)
for f in held: yrs[min(r['grant'][-4:] for r in lic if r['market'][1:] == f)] += pop[f]
print("people newly covered by year of first license:", {k: round(v/1e6, 1) for k, v in sorted(yrs.items())})
left = us - p
rec = max(yrs.values()); span = 2026 + 11/12 - 2021  # first license year to the Nov 2026 file
print(f"people with no license: {left/1e6:.1f}m; at the record year's pace {left/rec:.0f} years; at the 2021-26 average ({p/span/1e6:.1f}m a year) {left/(p/span):.0f} years")
