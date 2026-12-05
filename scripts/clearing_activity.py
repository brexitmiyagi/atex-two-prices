# Clearing pace, kept as separate series rather than one blended index.
# 1) The outcome: new 900 MHz broadband (3x3) county licenses granted each year, by count and by 2020 population.
# 2) Hard clearing steps on third-party 935-940 MHz site licenses: cancellations, and assignments of licenses into Anterix.
# Modifications are shown but left out of the headline, because a modification can be a retune or a routine technical change.
import os, csv, collections
from inputs import DATA
pop = {}
for r in csv.DictReader(open(os.path.join(DATA, 'census_county_pop_2020.csv'))):
    pop[r['fips']] = float(r['pop_2020_base'])
# One county can carry more than one license (a sale or partition to a utility issues a second one),
# so each county counts once, in the year its first broadband license was granted. Cancelled and terminated licenses are left out.
first = {}
for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_broadband_licenses.csv'))):
    if r['status'] != 'A':
        continue
    m, d, y = r['grant'].split('/')
    k = (y, m, d)
    if r['market'] not in first or k < first[r['market']]:
        first[r['market']] = k
grants, gpop = collections.Counter(), collections.Counter()
for mk, k in first.items():
    grants[k[0]] += 1; gpop[k[0]] += pop.get(mk[1:], 0)
e = collections.defaultdict(collections.Counter)
for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900_clearing_events.csv'))):
    e[(r['holder_now'], r['action'])][r['year']] += int(r['count'])
print("year: broadband county licenses granted (people covered, m) | third-party cancellations | assignments into Anterix | (third-party modifications)")
for y in [str(x) for x in range(2019, 2027)]:
    print(f"{y}: {grants[y]:>4} ({gpop[y]/1e6:5.1f}m) | {e[('third party','LICAN')][y]:>3} | {e[('Anterix','LIASS')][y]:>3} | ({e[('third party','LIMOD')][y]})")
print(f"total {sum(grants.values())} counties, {sum(gpop.values())/1e6:.1f}m people")
print("2026 runs to the 29 Nov 2026 ULS weekly file.")
