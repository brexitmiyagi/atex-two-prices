# The only public price for satellite-to-phone ACCESS (not ownership): AST SpaceMobile's usage rights to Ligado's L-band.
from inputs import I
mp = I['ligado_mhz'] * I['us_pop_2020']  # US only, so this overstates the per-unit price (the deal also covers Canada)
up = I['ligado_upfront'] + I['ligado_warrants_fv']
pv = up + I['ligado_annual_min'] / 0.10  # annual minimum as a perpetuity at 10%, revenue share ignored
print(f"AST-Ligado: ${up:.0f}m upfront incl. warrants + ${I['ligado_annual_min']:.0f}m/yr minimum, {I['ligado_mhz']:.0f} MHz x US pop = {mp/1000:.1f}bn MHz-POPs")
print(f"   upfront ${up/mp:.3f}/MHz-POP, annual ${I['ligado_annual_min']/mp:.4f}/MHz-POP, all-in PV ${pv/mp:.2f}/MHz-POP")
lowband = (I['spacex_grain_reported']/(I['grain_mhz']*I['us_pop_2020'])) / (I['spacex_echostar_total']/(I['spacex_echostar_mhz']*I['us_pop_2020']))
print(f"   low-band premium from SpaceX's own two deals: {lowband:.2f}x -> access at ${pv/mp*lowband:.2f}/MHz-POP")
print(f"   on Anterix's 3.0bn MHz-POPs: ${pv/mp*lowband*I['mhzpop_available']:.0f}m vs ${I['spacex_grain_reported']/(I['grain_mhz']*I['us_pop_2020'])*I['mhzpop_available']:.0f}m at Grain's sale price")
