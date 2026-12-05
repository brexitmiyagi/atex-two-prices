# Fair value at a higher cost of equity. 10% is generous for a company that burns cash and has little recurring revenue.
import io, contextlib, importlib
import model
with contextlib.redirect_stdout(io.StringIO()):
    import valuation
for r in (0.10, 0.12, 0.15):
    model.R = r
    model.ND = model.no_deal()[0]; model.ACC = model.access(1.9)
    with contextlib.redirect_stdout(io.StringIO()):
        v = importlib.reload(valuation)
    print(f"cost of equity {r:.0%}: no deal ${v.ND:.0f}, access ${v.ACC:.0f}, sale ${v.SALE:.0f} after tax; fair value ${v.FV:.0f}; range ${v.lo:.0f} to ${v.hi:.0f}")
