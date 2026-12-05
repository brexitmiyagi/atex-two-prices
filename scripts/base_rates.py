# Base rate for the sale odds: what happened to the spectrum holders publicly linked to satellite buyers in 2025-26.
# Anterix is listed for reference but left out of the count, since it's the company being priced.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'base_rates.csv'))))
for r in rows:
    print(f"{r['holder']:<18} {r['outcome']:<45} {r['buyer'] or '-':<16} {r['price_per_mhzpop'] or '-':>5}  pushed by: {r['forcing_event'] or 'nothing'}")
peers = [r for r in rows if r['holder'] != 'Anterix']
sat = [r for r in peers if r['outcome'] == 'agreed sale']
pushed = [r for r in peers if r['forcing_event']]
unpushed = [r for r in peers if not r['forcing_event']]
print(f"\nexcluding Anterix: {len(sat)} of {len(peers)} agreed a sale to a satellite buyer ({len(sat)/len(peers):.0%})")
print(f"with a regulatory or legal push: {sum(r in sat for r in pushed)} of {len(pushed)} agreed a satellite sale; {sum(r['outcome'] != 'no deal' and not r['outcome'].startswith('no deal') for r in pushed)} of {len(pushed)} did some deal")
print(f"with no push: {sum(r in sat for r in unpushed)} of {len(unpushed)} agreed a new sale or access deal in the period")
