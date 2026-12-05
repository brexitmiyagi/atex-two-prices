# County-by-county 10 MHz readiness, from FCC license records, checked against management's "40% of counties already
# cleared in the 10 MHz configuration" (Q1 and Q2 FY27 calls). Writes results/county_readiness.csv for the map.
# Status, one per county:
#   Anterix 3x3, no utility     broadband license held by Anterix and not leased to a utility
#   Utility 3x3                 broadband license sold or leased to a utility
#   No third parties on file    no broadband license, and no third-party site station on the 935-940 MHz downlink
#   Third parties under 0.5 MHz no broadband license; third parties hold less than 0.5 MHz of the 5 MHz downlink
#   Third parties 0.5 MHz+      no broadband license; third parties hold 0.5 MHz or more
# "No third parties on file" is an upper bound on clean: the 5x5 rule also counts stations within 70 miles of the
# county, geographic (MTA) licenses held by others aren't in the site file, and the railroads' ribbon license lists no sites.
import os, csv, io, contextlib, collections
import numpy as np
from scipy.spatial import cKDTree
from inputs import DATA
with contextlib.redirect_stdout(io.StringIO()):
    import channel_map as cm
HERE = os.path.dirname(os.path.abspath(__file__))
lic = [r for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_broadband_licenses.csv'))) if r['status'] == 'A']
held = collections.defaultdict(set)
for r in lic:
    held[r['market'][1:]].add('Anterix' if 'PDV' in r['licensee'] and not r['call'].startswith('L') else 'utility')
def status(f):
    if f in held:
        return 'Utility 3x3' if 'utility' in held[f] else 'Anterix 3x3, no utility'
    s = cm.site.get(f)
    if not s or int(s['third_party_licensees']) == 0: return 'No third parties on file'
    return 'Third parties under 0.5 MHz' if float(s['third_party_mhz']) < 0.5 else 'Third parties 0.5 MHz+'
# distance to Class I mainline, as in railroad_footprint.py
def xyz(lat, lon):
    la, lo = np.radians(lat), np.radians(lon)
    return np.c_[np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)]
rail = list(csv.DictReader(open(os.path.join(DATA, 'class1_mainline_points.csv'))))
tree = cKDTree(xyz(np.array([float(r['lat']) for r in rail]), np.array([float(r['lon']) for r in rail])))
gaz = list(csv.DictReader(open(os.path.join(DATA, 'census_gazetteer_counties_2020.txt')), delimiter='\t'))
lat = np.array([float(g['INTPTLAT']) for g in gaz]); lon = np.array([float(g[[k for k in g if k.strip() == 'INTPTLONG'][0]]) for g in gaz])
d, _ = tree.query(xyz(lat, lon)); miles = dict(zip([g['GEOID'] for g in gaz], 2 * 3958.8 * np.arcsin(d / 2)))
rows, agg = [], collections.defaultdict(lambda: [0, 0])
for f in sorted(cm.pop):
    st = status(f); s = cm.site.get(f, {})
    m = miles.get(f)
    rows.append([f, cm.name[f], cm.pop[f], st, s.get('third_party_licensees', '0'), round(float(s.get('third_party_mhz', 0) or 0), 2),
                 '' if m is None else round(m), '' if m is None else ('yes' if m <= 70 else 'no')])
    agg[st][0] += 1; agg[st][1] += cm.pop[f]
with open(os.path.join(HERE, '..', 'results', 'county_readiness.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['fips', 'county', 'population_2020', 'status', 'third_party_licensees', 'third_party_mhz_of_5', 'miles_to_class1_mainline', 'within_70_miles'])
    w.writerows(rows)
n, us = len(rows), sum(cm.pop.values())
for st in ('Anterix 3x3, no utility', 'Utility 3x3', 'No third parties on file', 'Third parties under 0.5 MHz', 'Third parties 0.5 MHz+'):
    c, p = agg[st]; print(f"{st}: {c} counties ({c/n:.1%}), {p/1e6:.1f}m people ({p/us:.1%})")
clean_c = agg['No third parties on file'][0] + agg['Anterix 3x3, no utility'][0] + agg['Utility 3x3'][0]
clean_p = agg['No third parties on file'][1] + agg['Anterix 3x3, no utility'][1] + agg['Utility 3x3'][1]
print(f"licensed or with no third party on file (upper bound on 'cleared'): {clean_c/n:.0%} of counties, {clean_p/us:.0%} of people; management says 40% of counties")
big = sorted(cm.pop, key=lambda f: -cm.pop[f])[:100]
print(f"of the 100 most populous counties: {sum(1 for f in big if status(f).startswith('Third'))} have third-party stations on the downlink, {sum(1 for f in big if status(f) == 'No third parties on file')} have none on file, {sum(1 for f in big if '3x3' in status(f))} are 3x3 licensed")
