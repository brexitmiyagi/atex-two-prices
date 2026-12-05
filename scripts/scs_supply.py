# How much spectrum the FCC's 29 Oct 2026 notice would open to direct-to-device.
from inputs import I
a, b = I['scs_existing_mhz'], I['scs_additional_mhz']
print(f"SCS spectrum today {a:.0f} MHz, up to {a+b:.0f} MHz proposed ({b/a:+.0%})")
