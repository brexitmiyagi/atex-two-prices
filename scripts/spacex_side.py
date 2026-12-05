# What 900 MHz could be worth from SpaceX's side, using only what SpaceX has paid and disclosed.
# SpaceX does not report Starlink Mobile revenue on its own (it sits inside Enterprise & Government),
# so there is no way to build a per-subscriber value for direct-to-cell spectrum from its filings.
from inputs import I
POP = I['us_pop_2020']
echo = I['spacex_echostar_total'] / (I['spacex_echostar_mhz'] * POP)
grain = I['spacex_grain_reported'] / (I['grain_mhz'] * POP)
print(f"EchoStar AWS-4/H-Block/AWS-3, $19.6bn for up to 65 MHz: ${echo:.2f}/MHz-POP (mid-band, disclosed in the 10-Q)")
print(f"Grain 800 MHz, reported $8bn for 14 MHz: ${grain:.2f}/MHz-POP (low-band, reported, not filed)")
q3_consumer, q3_eg = 3121, 2127   # SpaceX 10-Q Q3 2026 revenue disaggregation, $m
for p in (0.86, 1.30, 1.72):
    cost = p * 2905
    print(f"all 2,905m Anterix MHz-POPs at ${p:.2f}: ${cost/1e3:.1f}bn = {cost/q3_consumer:.1f} quarters of Starlink consumer revenue, {cost/(q3_consumer+q3_eg):.1f} quarters of consumer plus E&G")
