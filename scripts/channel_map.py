# Who sits on the 935-940 MHz downlink in each county, from FCC site-based licenses (l_LMcomm + l_LMpriv, 29 Nov 2026).
# build_site_extract_from_uls.py makes data/fcc_uls_900mhz_site_stations_by_county.csv from the raw ULS files.
# A 5x5 license needs every incumbent in the narrowband segments cleared or protected (FCC 26-9 para 31), so third-party
# stations are the work left to do. This understates it: the rule also counts stations within 70 miles of the county,
# and geographic (MTA) licenses held by others are not in this file.
import os, csv, re, collections
from inputs import DATA
ABBR = {'Alabama':'AL','Alaska':'AK','Arizona':'AZ','Arkansas':'AR','California':'CA','Colorado':'CO','Connecticut':'CT','Delaware':'DE','District of Columbia':'DC','Florida':'FL','Georgia':'GA','Hawaii':'HI','Idaho':'ID','Illinois':'IL','Indiana':'IN','Iowa':'IA','Kansas':'KS','Kentucky':'KY','Louisiana':'LA','Maine':'ME','Maryland':'MD','Massachusetts':'MA','Michigan':'MI','Minnesota':'MN','Mississippi':'MS','Missouri':'MO','Montana':'MT','Nebraska':'NE','Nevada':'NV','New Hampshire':'NH','New Jersey':'NJ','New Mexico':'NM','New York':'NY','North Carolina':'NC','North Dakota':'ND','Ohio':'OH','Oklahoma':'OK','Oregon':'OR','Pennsylvania':'PA','Rhode Island':'RI','South Carolina':'SC','South Dakota':'SD','Tennessee':'TN','Texas':'TX','Utah':'UT','Vermont':'VT','Virginia':'VA','Washington':'WA','West Virginia':'WV','Wisconsin':'WI','Wyoming':'WY'}
def norm(s):
    s = s.upper().replace('.', '').replace("'", '')
    s = re.sub(r'\s+(COUNTY|PARISH|BOROUGH|CENSUS AREA|MUNICIPALITY|CITY AND BOROUGH)$', '', s)
    return s.replace('SAINT ', 'ST ').strip()
pop, name, key = {}, {}, {}
for r in csv.DictReader(open(os.path.join(DATA, 'census_county_pop_2020.csv'))):
    pop[r['fips']] = int(r['pop_2020_base']); name[r['fips']] = r['county']
    cty, st = r['county'].rsplit(', ', 1)
    if st in ABBR: key[(norm(cty), ABBR[st])] = r['fips']
bb = {r['market'][1:] for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_broadband_licenses.csv'))) if r['status'] == 'A'}
site = {}
for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_site_stations_by_county.csv'))):
    f = key.get((norm(r['county']), r['state']))
    if f: site[f] = r
us = sum(pop.values())
def tier(f):
    if f in bb: return '1 already 3x3 licensed'
    s = site.get(f)
    if not s or int(s['third_party_licensees']) == 0: return '2 no third-party stations on file'
    if float(s['third_party_mhz']) < 0.5: return '3 third parties hold under 0.5 MHz of the 5 MHz downlink'
    return '4 third parties hold 0.5 MHz or more'
agg = collections.defaultdict(lambda: [0, 0])
for f in pop: t = tier(f); agg[t][0] += 1; agg[t][1] += pop[f]
print("US counties by how much third-party 900 MHz sits on the downlink:")
for t in sorted(agg): print(f"   {t}: {agg[t][0]} counties, {agg[t][1]/1e6:.1f}m people ({agg[t][1]/us:.1%})")
print("ten largest counties:")
for f in sorted(pop, key=lambda f: -pop[f])[:10]:
    s = site.get(f, {})
    print(f"   {name[f]}: {'3x3 licensed' if f in bb else 'no broadband license'}, {s.get('third_party_licensees','0')} third-party licensees holding {float(s.get('third_party_mhz',0)):.2f} MHz of 5")
# supply curve: clean 10 MHz delivered easiest tier first, at the observed 3x3 licensing pace (people per year)
lic = [r for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_broadband_licenses.csv'))) if r['status'] == 'A']
order = sorted(pop, key=lambda f: (tier(f), -pop[f]))
cum, tot = [], 0
for f in order: tot += pop[f]; cum.append(tot)
for label, pace in (('record 2025 pace', 24.6e6), ('2021-26 average pace', 9.4e6)):
    yrs = {}
    for share in (0.25, 0.5, 0.75, 0.9):
        yrs[share] = round(share * us / pace, 1)
    print(f"years to clean 10 MHz for 25/50/75/90% of people at the {label}: {yrs}")
with open(os.path.join(DATA, '..', 'results', 'supply_curve.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['year', 'record 2025 pace (% of US)', '2021-26 average pace (% of US)'])
    for y in range(0, 31):
        w.writerow([2026 + y, round(min(1, 24.6e6 * y / us) * 100, 1), round(min(1, 9.4e6 * y / us) * 100, 1)])
