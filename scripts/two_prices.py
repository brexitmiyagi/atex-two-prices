# The same 800 MHz licenses, sold twice. T-Mobile to Grain (closed 10 Aug 2026), Grain to SpaceX (signed 8 Oct 2026).
# The ratio doesn't depend on how you count MHz-POPs. The per MHz-POP figures assume 14 MHz over the 2020 census.
from inputs import I
mp = I['grain_mhz'] * I['us_pop_2020']  # million MHz-POPs
a, b = I['tmus_grain_total'], I['spacex_grain_reported']
print(f"T-Mobile to Grain: ${a/1000:.1f}bn (cash {I['tmus_grain_cash']/1000:.1f}bn + 600 MHz licenses {I['tmus_grain_600mhz']/1000:.2f}bn)")
print(f"Grain to SpaceX (reported): ${b/1000:.1f}bn, {b/a:.2f}x the first price, 59 days later")
print(f"per MHz-POP on {I['grain_mhz']:.0f} MHz x {I['us_pop_2020']:.1f}m people = {mp/1000:.2f}bn MHz-POPs: ${a/mp:.2f} then ${b/mp:.2f}")
print(f"SpaceX's reported price is {b/I['spacex_marketcap']:.2%} of SpaceX's market cap")
print("T-Mobile signed with Grain on 30 May 2025 and closed 10 Aug 2026; it keeps "
      f"{I['tmus_upside_share']:.0%} of Grain's later proceeds above invested capital, expenses and a return")
