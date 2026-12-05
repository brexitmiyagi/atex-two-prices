# Rebuild management's "about 3 billion MHz-POPs available" from FCC and Census data, then split it by how hard it is.
import os, csv, re, collections
from inputs import DATA
import channel_map as cm   # reuses its county tiers
pop, tier = cm.pop, cm.tier
lic = [r for r in csv.DictReader(open(os.path.join(DATA, 'fcc_uls_900mhz_broadband_licenses.csv'))) if r['status'] == 'A']
held = collections.defaultdict(set)
for r in lic: held[r['market'][1:]].add('Anterix' if 'PDV' in r['licensee'] else ('lease' if r['call'].startswith('L') else 'utility'))
us10 = sum(pop.values()) * 10 / 1e6
sold = sum(pop[f] for f, s in held.items() if 'Anterix' not in s) * 10 / 1e6
leased = sum(pop[f] for f, s in held.items() if 'Anterix' in s and 'lease' in s) * 10 / 1e6
avail = us10 - sold - leased
print(f"\nUS x 10 MHz = {us10:,.0f}m MHz-POPs; less sold-to-utility counties {sold:,.0f}m and leased counties {leased:,.0f}m = {avail:,.0f}m  (management: ~3,000m)")
t = collections.defaultdict(float)
for f in pop:
    s = held.get(f, set())
    if 'utility' in s or 'lease' in s: continue
    t['0 Anterix 3x3, no utility' if 'Anterix' in s else tier(f)] += pop[f] * 10 / 1e6
for k in sorted(t): print(f"   {k}: {t[k]:,.0f}m MHz-POPs ({t[k]/avail:.0%})")
for share in (0.3, 0.5, 0.7):
    print(f"if the railroads' ribbon keeps {share:.0%} of it at 6 MHz: {avail*(1-share) + avail*share*0.6:,.0f}m MHz-POPs")
