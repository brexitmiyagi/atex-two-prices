# What the stock pays per MHz-POP for the spectrum management says is still for sale.
from inputs import I
cap = I['price_2026_12_04'] * I['shares_outstanding'] / 1e6
ev = cap - I['cash'] + I['debt']
print(f"market cap ${cap:,.0f}m, enterprise value ${ev:,.0f}m")
print(f"EV per available MHz-POP: ${ev/I['mhzpop_available']:.2f}")
add = (I['price_2026_12_04'] - I['price_2026_11_25']) * I['shares_outstanding'] / 1e6
print(f"value added 25 Nov to 4 Dec: ${add:,.0f}m ({I['price_2026_12_04']/I['price_2026_11_25']-1:+.0%})")
