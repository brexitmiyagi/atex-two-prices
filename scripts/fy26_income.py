# Where FY26's reported profit came from (FY26 10-K). The exchange gain is non-cash: narrowband licenses swapped for
# broadband ones. From 1 Jan 2026 new spectrum sales are booked as revenue and cost of sales (gross) rather than as a gain.
from inputs import I
print(f"FY26 spectrum revenue ${I['fy26_spectrum_revenue']:.1f}m; operating expenses ${I['fy26_operating_expenses']:.1f}m")
print(f"gain on exchanging narrowband for broadband licenses ${I['fy26_gain_on_exchange']:.1f}m; gain on selling licenses ${I['fy26_gain_on_sale']:.1f}m")
print(f"net income ${I['fy26_net_income']:.1f}m; net income less the exchange gain ${I['fy26_net_income'] - I['fy26_gain_on_exchange']:.1f}m (ignoring any tax on the gain)")
