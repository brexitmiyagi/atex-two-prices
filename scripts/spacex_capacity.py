# Why would SpaceX want 900 MHz? Capacity and coverage arithmetic, and how the options compare.
import math, os, csv
from inputs import DATA
fspl = lambda f1, f2: 20 * math.log10(f2 / f1)   # extra free-space path loss going from f1 to f2 (same distance)
print(f"Anterix 900 MHz downlink (937.5) vs Grain 800 MHz downlink (865.5): {fspl(865.5, 937.5):.1f} dB worse")
print(f"Anterix 900 MHz vs EchoStar AWS-4 downlink (~2190 MHz): {fspl(937.5, 2190):.1f} dB better")
print(f"Comcast 600 MHz downlink (~619.5) vs Anterix 900: {fspl(619.5, 937.5):.1f} dB better than Anterix")
lowband_dl = 7.0
print(f"Low-band downlink SpaceX has with Grain: {lowband_dl:.0f} MHz; adding Anterix 5 MHz = +{5/lowband_dl:.0%}; adding Comcast 5 MHz = +{5/lowband_dl:.0%}; NextNav 10 MHz = +{10/lowband_dl:.0%}")
total_dl = 7 + 20 + 5 + 15   # Grain 7, AWS-4 20 down, H-block 5 down, AWS-3 unpaired 15 (all downlink), PCS G via T-Mobile not counted
print(f"Share of SpaceX's owned downlink MHz Anterix would add: {5/total_dl:.0%} (on ~{total_dl} MHz of downlink across Grain + EchoStar)")
print("\nThe alternatives SpaceX itself named or analysts named, scored on what made Grain worth $1.72:")
score = {}
for r in csv.DictReader(open(os.path.join(DATA, 'spacex_options.csv'))):
    s = (r['phones_today'] != 'none') + ('nationwide' in r['license_structure'] or 'PEA' in r['license_structure']) + ('needs' not in r['rule_status'] and 'not yet' not in r['license_structure']) + (float(r['downlink_mhz']) >= 7)
    score[r['holder']] = s
    print(f"   {r['band']} ({r['holder']}): {r['downlink_mhz']} MHz down, phones: {r['phones_today']}; {r['license_structure']}; {r['rule_status']} -> {s}/4")
print("ranking:", [k for k, v in sorted(score.items(), key=lambda kv: -kv[1])])
