# NextNav (NN) on the same tests as Anterix: what it holds, what it costs per MHz-POP, and where its rules stand.
from inputs import I
POP = I['us_pop_2020']
ev_nn = I['nextnav_tev']                      # Seeking Alpha TEV, 5 Dec 2026
lo = ev_nn / (12 * POP)                       # if all 12 MHz covered everyone
hi = ev_nn / (8 * 0.90 * POP)                 # the 8 MHz block only, at 90% coverage (10-Q: "over 90%")
ev_atex = I['price_2026_12_04'] * I['shares_outstanding'] / 1e6 - I['cash'] - I['debt']
print(f"NextNav EV ${ev_nn:,.0f}m -> ${lo:.2f} to ${hi:.2f} per MHz-POP on today's 12 MHz (rules for broadband not written; NPRM in interagency review)")
print(f"Anterix EV ${ev_atex:,.0f}m -> ${ev_atex/2905:.2f} per MHz-POP on 2,905m deliverable, ${ev_atex/I['mhzpop_available']:.2f} on management's 3,000m")
