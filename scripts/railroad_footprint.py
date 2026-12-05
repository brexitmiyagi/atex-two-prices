# How much of Anterix's inventory sits under the railroads' 900 MHz ribbon license.
# The FCC (FCC 26-9 para 29) says the AAR ribbon covers a 140-mile-wide swath along railroad rights-of-way across a
# majority of CONUS, i.e. within ~70 miles of the track. The license record in ULS (WPSF894) carries no map, so I use
# the US DOT/FRA Class I mainline network (geo.dot.gov, North_American_Class_1_Rail, net = 'M') as the proxy, and
# test each county's census internal point against it. If the ribbon follows fewer lines than all Class I mainline,
# this overstates; if it also follows regional railroads, it understates.
import os, csv, math
import numpy as np
from scipy.spatial import cKDTree
from inputs import DATA
def xyz(lat, lon):
    la, lo = np.radians(lat), np.radians(lon)
    return np.c_[np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)]
rail = list(csv.DictReader(open(os.path.join(DATA, 'class1_mainline_points.csv'))))
tree = cKDTree(xyz(np.array([float(r['lat']) for r in rail]), np.array([float(r['lon']) for r in rail])))
gaz = list(csv.DictReader(open(os.path.join(DATA, 'census_gazetteer_counties_2020.txt')), delimiter='\t'))
pop = {r['fips']: int(r['pop_2020_base']) for r in csv.DictReader(open(os.path.join(DATA, 'census_county_pop_2020.csv')))}
R_MI = 3958.8
lat = np.array([float(g['INTPTLAT']) for g in gaz]); lon = np.array([float(g[[k for k in g if k.strip() == 'INTPTLONG'][0]]) for g in gaz])
d, _ = tree.query(xyz(lat, lon))
miles = 2 * R_MI * np.arcsin(d / 2)
conus = lambda g: g['USPS'] not in ('AK', 'HI', 'PR')
inside = {g['GEOID']: m <= 70 for g, m in zip(gaz, miles)}
dist = {g['GEOID']: m for g, m in zip(gaz, miles)}
tot = sum(p for f, p in pop.items() if f in inside)
cpop = sum(p for g in gaz if conus(g) for p in [pop.get(g['GEOID'], 0)])
inp = sum(pop.get(g['GEOID'], 0) for g in gaz if conus(g) and inside[g['GEOID']])
print(f"CONUS counties within 70 miles of Class I mainline: {sum(1 for g in gaz if conus(g) and inside[g['GEOID']])} of {sum(1 for g in gaz if conus(g))}; people {inp/1e6:.1f}m of {cpop/1e6:.1f}m ({inp/cpop:.1%})")
# share of Anterix's unsold, unleased inventory (from inventory_rebuild logic)
import collections
lic = [r for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_broadband_licenses.csv'))) if r['status'] == 'A']
held = collections.defaultdict(set)
for r in lic: held[r['market'][1:]].add('Anterix' if 'PDV' in r['licensee'] else ('lease' if r['call'].startswith('L') else 'utility'))
avail = {f: p for f, p in pop.items() if not ('utility' in held.get(f, set()) or 'lease' in held.get(f, set()))}
a_tot = sum(avail.values()) * 10 / 1e6
a_in = sum(p for f, p in avail.items() if inside.get(f)) * 10 / 1e6
print(f"Anterix's unsold, unleased inventory under the ribbon swath: {a_in:,.0f}m of {a_tot:,.0f}m MHz-POPs ({a_in/a_tot:.0%})")
for k in (35, 50, 100):
    s = sum(p for f, p in avail.items() if dist.get(f, 999) <= k) * 10 / 1e6
    print(f"   sensitivity, within {k} miles: {s/a_tot:.0%}")
print(f"inventory if the swath stays at 6 MHz: {a_tot - a_in*0.4:,.0f}m MHz-POPs")
