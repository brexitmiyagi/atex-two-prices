# Generic option structures priced at mid on the 4 Dec 2026 close. Illustrations, not advice.
import os, csv
from inputs import DATA, I
S = I['price_2026_12_04']
q = {(r['expiry'], float(r['strike'])): r for r in csv.DictReader(open(os.path.join(DATA, 'atex_options_close_2026-12-04.csv')))}
mid = lambda e, k, cp: (float(q[(e, k)][cp + '_bid']) + float(q[(e, k)][cp + '_ask'])) / 2
F, M = '2027-02-19', '2027-05-21'
c130 = mid(F, 130, 'call'); print(f"Covered call: own at ${S}, sell Feb-27 $130 call for ${c130:.2f} ({c130/S:.1%} of the price); upside capped at $130, downside cushioned to ${S-c130:.2f}")
p90, c140 = mid(M, 90, 'put'), mid(M, 140, 'call'); print(f"Collar: buy May-27 $90 put ${p90:.2f}, sell May-27 $140 call ${c140:.2f} -> net credit ${c140-p90:.2f}; floor $90, cap $140")
c150 = mid(F, 150, 'call'); cr = c130 - c150; print(f"Bear call spread: sell Feb-27 $130 call / buy $150 call -> credit ${cr:.2f}, max loss ${20-cr:.2f}, breakeven ${130+cr:.2f}")
p100, p70 = mid(M, 100, 'put'), mid(M, 70, 'put'); print(f"Put spread: buy May-27 $100 put / sell $70 put -> cost ${p100-p70:.2f}, max gain ${30-(p100-p70):.2f} below $70")
