# What changes my number, written down before the events. Each event moves the sale odds, the access odds
# or the years to cash; the fair value is recomputed with the same model.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import valuation as v
ND, ACC, FULL = v.ND, v.ACC, v.FULL
def fv(ps, pa=v.PA, price=1.30, years=3):
    return ps * v.sale(price, FULL, years) + pa * ACC + (1 - ps - pa) * ND
EVENTS = [
    ("Today", fv(0.20)),
    ("FCC publishes the 5x5 effective date (expected around mid-January)", fv(0.20)),
    ("No effective-date notice by 31 March 2027", fv(0.15, years=3.5)),
    ("FCC adopts the FCC 26-71 proposal that satellites can't meet build-out", fv(0.12)),
    ("Window opens and Anterix files 5x5 applications in two of the ten largest counties", fv(0.25, years=2.5)),
    ("Anterix and AAR file an agreement, or Anterix files a workable ribbon protection plan", fv(0.30, years=2.5)),
    ("First 5x5 license granted in a top-ten county", fv(0.30, years=2.5)),
    ("3GPP adds a 5 MHz channel to band 106", fv(0.25, years=2.5)),
    ("SpaceX and Anterix appear together in the docket (joint filing or ex parte meeting)", fv(0.40, years=2.5)),
    ("Signed sale to SpaceX at $1.30, closing in about a year", (v.sale(1.30, FULL, 1))),
    ("Signed sale to SpaceX at $1.72, closing in about a year", (v.sale(1.72, FULL, 1))),
]
for name, value in EVENTS:
    print(f"{name}: ${value:.0f}")

# T-Mobile's 10-K or the Grain closing shows the real SpaceX price: rerun valuation.py with that price in place of $1.72.
