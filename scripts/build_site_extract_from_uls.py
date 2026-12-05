import collections, csv, json
res = collections.defaultdict(lambda: collections.defaultdict(set))  # (county,state) -> holder -> set of channel centers
lic_names = {}
for d in ['lmc', 'lmp']:
    fr = collections.defaultdict(list)
    for l in open(f'{d}/fr900.dat', encoding='latin-1'):
        p = l.split('|')
        try: f = float(p[10])
        except: continue
        fr[p[1]].append((p[6], round(f, 5)))
    ids = set(fr)
    status = {}; svc = {}
    for l in open(f'{d}/HD.dat', encoding='latin-1'):
        p = l.split('|')
        if p[1] in ids: status[p[1]] = p[5]; svc[p[1]] = p[6]
    name = {}
    for l in open(f'{d}/EN.dat', encoding='latin-1'):
        p = l.split('|')
        if p[1] in ids and p[5] == 'L': name[p[1]] = p[7]
    loc = {}
    for l in open(f'{d}/LO.dat', encoding='latin-1'):
        p = l.split('|')
        if p[1] in ids and len(p) > 15: loc[(p[1], p[8])] = (p[13].strip().upper(), p[14].strip().upper())
    for i, v in fr.items():
        if status.get(i) != 'A': continue
        n = name.get(i, '?')
        who = 'Anterix' if ('PDV' in n or 'ANTERIX' in n.upper()) else n
        for locn, f in v:
            c = loc.get((i, locn))
            if not c or not c[0]: continue
            res[c][who].add(f)
            lic_names[who] = 1
out = []
for (cty, st), h in res.items():
    ant = len(h.get('Anterix', set())) * 0.0125
    others = {k: v for k, v in h.items() if k != 'Anterix'}
    oth_ch = set().union(*others.values()) if others else set()
    out.append(dict(county=cty, state=st, anterix_site_mhz=round(ant, 4), third_party_licensees=len(others), third_party_mhz=round(len(oth_ch) * 0.0125, 4),
                    top_third=';'.join(sorted(others, key=lambda k: -len(others[k]))[:3])))
w = csv.DictWriter(open('site_based_900_by_county.csv', 'w', newline=''), fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(len(out), 'counties with site-based 935-940 stations')
