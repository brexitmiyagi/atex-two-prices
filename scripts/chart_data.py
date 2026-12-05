# Writes the CSVs behind the four charts in the post.
import os, csv
from inputs import I, rows, HERE
OUT = os.path.join(HERE, '..', 'results')
mp = I['grain_mhz'] * I['us_pop_2020']
ev = I['price_2026_12_04'] * I['shares_outstanding'] / 1e6 - I['cash']
ladder = [
    ('Anterix today (enterprise value, gross)', ev / I['mhzpop_available']),
    ('T-Mobile sells to Grain, Aug 2026', I['tmus_grain_total'] / mp),
    ('SpaceX buys EchoStar mid band', I['spacex_echostar_total'] / (I['spacex_echostar_mhz'] * I['us_pop_2020'])),
    ('600 MHz auction average (Treasury reference)', I['anti_windfall_cap']),
    ('Sale price $115.06 needs, net of costs', 1.25),  # solved in deal_value.py
    ('Utility average, 12 deals (company)', I['utility_avg_price']),
    ('Grain sells to SpaceX, Oct 2026 (reported)', I['spacex_grain_reported'] / mp),
]
with open(os.path.join(OUT, 'chart1_price_ladder.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['Price', 'USD per MHz-POP'])
    for k, v in ladder: w.writerow([k, round(v, 2)])
f4 = rows('form4_2026.csv')
sold = sum(float(r['shares']) * float(r['price']) for r in f4 if r['code'] == 'S') / 1e6
noplan = sum(float(r['shares']) * float(r['price']) for r in f4 if r['code'] == 'S' and r['plan_10b5_1'] == '0') / 1e6
bought = sum(float(r['shares']) * float(r['price']) for r in f4 if r['code'] == 'P') / 1e6
with open(os.path.join(OUT, 'chart4_insiders_vs_buyback.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['Item', '$ millions'])
    w.writerow(['Insider open-market sales, 2026', round(sold, 1)])
    w.writerow(['...of which outside 10b5-1 plans', round(noplan, 1)])
    w.writerow(['Insider purchases, 2026', round(bought, 1)])
    w.writerow(['Company buybacks, Apr to Sep 2026', I['buyback_used_q2']])
    w.writerow(['Buybacks under the 2023 program, three years', I['buyback_2023_program_used']])
    w.writerow(['Buyback authorisation, renewed Sep 2026', I['buyback_authorised']])
print(open(os.path.join(OUT, 'chart1_price_ladder.csv')).read()); print(open(os.path.join(OUT, 'chart4_insiders_vs_buyback.csv')).read())

# Odds of a satellite sale on Grain terms against my clearing assumption, value per share.
awp = I['fcc_inventory_share'] * I['mhzpop_available'] * I['anti_windfall_cap']
sh = (I['shares_outstanding'] + I['dilutive_securities']) / 1e6
nodeal = I['price_2025_12_31'] * 10 / 6
gross = I['mhzpop_available'] * I['spacex_grain_reported'] / mp
with open(os.path.join(OUT, 'chart3_odds_table.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['Odds of a sale on Grain terms', 'Clearing $0m', 'Clearing $250m', 'Clearing $500m'])
    for q in (0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.58):
        vals = []
        for c in (0, 250, 500):
            deal = ((gross - awp - c) / 1.1 ** 2 + I['cash']) / sh
            vals.append(round(q * deal + (1 - q) * nodeal))
        w.writerow([f'{q:.0%}'] + vals)
print(open(os.path.join(OUT, 'chart3_odds_table.csv')).read())
