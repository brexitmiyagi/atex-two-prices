# Form 4s filed in 2026, deduplicated across amendments. Code S = open-market sale, P = purchase.
from inputs import rows
f = rows('form4_2026.csv'); S = [r for r in f if r['code'] == 'S']; P = [r for r in f if r['code'] == 'P']
v = sum(float(r['shares']) * float(r['price']) for r in S)
print(f"open-market sales: {len(S)} lines, {sum(float(r['shares']) for r in S):,.0f} shares, ${v/1e6:.1f}m; purchases: {len(P)}")
px = [float(r['price']) for r in S]; print(f"sale prices ${min(px):.2f} to ${max(px):.2f}")
by = {}
for r in S: by[r['owner']] = by.get(r['owner'], 0) + float(r['shares']) * float(r['price'])
for k, x in sorted(by.items(), key=lambda t: -t[1]): print(f"   {k}: ${x/1e6:.2f}m")
from inputs import I
o = sum(float(r['shares']) * float(r['price']) for r in S if r['plan_10b5_1'] == '0')
print(f"sold outside 10b5-1 plans (box not ticked on the Form 4): ${o/1e6:.1f}m")
print(f"2023 buyback: ${I['buyback_2023_program_used']}m used of ${I['buyback_authorised']:.0f}m ({I['buyback_2023_program_used']/I['buyback_authorised']:.0%}); avg paid ${I['buyback_fy25_avg_price']} FY25, ${I['buyback_fy26_avg_price']} FY26")
