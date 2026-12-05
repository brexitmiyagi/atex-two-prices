# Weekly tracker for the ATEX call. Run it once a week and paste the output into an update if anything moved.
#   python scripts/tracker.py --since 2026-12-05
# It checks, since the date given:
#   1. FCC dockets: new filings in WT 24-99 (900 MHz rules), WT 26-313 (SpaceX-Grain) and GN 26-281 (satellite rulemaking),
#      flagging anything from Anterix, the railroads (AAR) or SpaceX
#   2. Federal Register: anything on the 896-901/935-940 MHz band (the 5x5 effective-date notice would show up here)
#   3. SEC: Anterix Form 4s and 8-Ks
#   4. 3GPP: the status of every band n106 / band 106 document in the latest radio working group and plenary lists
#      (needs openpyxl; skipped without it)
#   5. FCC licenses (optional, --uls): count of 900 MHz broadband licenses by width, from the weekly ULS file (large download)
# Plain Python 3. The ECFS API takes a free key from api.data.gov; DEMO_KEY works for light use.
import argparse, datetime as dt, io, json, os, re, sys, urllib.request, urllib.parse, zipfile

UA = {'User-Agent': 'IMB-research research@example.org'}
def get(url, params=None, headers=UA):
    if params: url += '?' + urllib.parse.urlencode(params, doseq=True)
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as r: return r.read()

def ecfs(since, key):
    print("\n1. FCC dockets since", since)
    for p in ('24-99', '26-313', '26-281'):
        try:
            d = json.loads(get('https://publicapi.fcc.gov/ecfs/filings', {'api_key': key, 'proceedings.name': p,
                               'sort': 'date_disseminated,DESC', 'limit': 100}))
        except Exception as e:
            print(f"   {p}: couldn't read ({e})"); continue
        rows = [f for f in d.get('filing', []) if f.get('date_disseminated', '')[:10] >= since]
        print(f"   {p}: {len(rows)} new filing(s)")
        for f in rows:
            who = ', '.join(x.get('name', '') for x in f.get('filers', []))
            flag = '  <== WATCH' if re.search(r'(?i)anterix|american railroads|space exploration|spacex', who) else ''
            print(f"      {f['date_disseminated'][:10]}  {f.get('submissiontype', {}).get('description', '')[:22]:22}  {who[:60]}{flag}")

def fedreg(since):
    print("\n2. Federal Register since", since)
    try:
        d = json.loads(get('https://www.federalregister.gov/api/v1/documents.json', {
            'conditions[term]': '"896-901/935-940"', 'conditions[agencies][]': 'federal-communications-commission',
            'conditions[publication_date][gte]': since, 'fields[]': ['title', 'publication_date', 'html_url', 'type']}))
    except Exception as e:
        print(f"   couldn't read ({e})"); return
    res = d.get('results', [])
    print(f"   {len(res)} document(s)")
    for r in res: print(f"      {r['publication_date']}  {r['type']}  {r['title'][:90]}  {r['html_url']}")

def edgar(since):
    print("\n3. SEC filings since", since)
    try:
        d = json.loads(get('https://data.sec.gov/submissions/CIK0001304492.json'))
    except Exception as e:
        print(f"   couldn't read ({e})"); return
    r = d['filings']['recent']
    n = 0
    for i, form in enumerate(r['form']):
        if r['filingDate'][i] >= since and form in ('4', '8-K', '10-Q', '10-K', 'SC 13D', 'SC 13D/A', 'SCHEDULE 13D', 'SCHEDULE 13D/A'):
            n += 1; print(f"      {r['filingDate'][i]}  {form:14}  https://www.sec.gov/Archives/edgar/data/1304492/{r['accessionNumber'][i].replace('-', '')}/{r['primaryDocument'][i]}")
    print(f"   {n} filing(s)")

def tgpp():
    print("\n4. 3GPP band 106 documents (latest radio working group and plenary lists)")
    try:
        import openpyxl
    except ImportError:
        print("   openpyxl not installed, skipped (pip install openpyxl)"); return
    for base, pat in (('https://www.3gpp.org/ftp/tsg_ran/WG4_Radio/', r'TSGR4_\d+(?:bis)?'), ('https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/', r'TSGR_\d+')):
        try:
            meets = sorted(set(re.findall(pat, get(base).decode('utf8', 'ignore'))), key=lambda m: (int(re.findall(r'\d+', m)[-1]), m))
        except Exception as e:
            print(f"   couldn't list {base} ({e})"); continue
        for m in reversed(meets):
            try:
                html = get(base + m + '/Docs/').decode('utf8', 'ignore')
            except Exception:
                continue
            xl = re.findall(r'href="([^"]*\.xlsx)"', html)
            if not xl: continue
            wb = openpyxl.load_workbook(io.BytesIO(get(xl[0])), read_only=True); ws = wb.worksheets[0]; hdr = None; hits = 0
            for row in ws.iter_rows(values_only=True):
                if hdr is None:
                    if row and 'TDoc' in [str(c) for c in row if c]: hdr = [str(c) for c in row]
                    continue
                d = dict(zip(hdr, row)); t = str(d.get('Title', ''))
                if re.search(r'(?i)\bn106\b|band 106', t):
                    hits += 1; print(f"      {m}  {d.get('TDoc')}  {d.get('TDoc Status')}  {t[:80]}")
            print(f"   {m}: {hits} band 106 document(s)")
            break

def uls():
    print("\n5. FCC 900 MHz broadband licenses (weekly ULS file)")
    z = zipfile.ZipFile(io.BytesIO(get('https://data.fcc.gov/download/pub/uls/complete/l_market.zip')))
    ids = {}
    with z.open('HD.dat') as f:
        for line in io.TextIOWrapper(f, encoding='latin-1'):
            c = line.split('|')
            if len(c) > 6 and c[6] == 'BS' and c[5] == 'A': ids[c[1]] = c[4]
    width = {}
    with z.open('MF.dat') as f:   # market frequency records: lower and upper frequency per license
        for line in io.TextIOWrapper(f, encoding='latin-1'):
            c = line.split('|')
            if len(c) > 7 and c[1] in ids:
                try: width[c[1]] = width.get(c[1], 0) + (float(c[7]) - float(c[6]))
                except ValueError: pass
    six = sum(1 for w in width.values() if abs(w - 6) < 0.6)
    ten = sum(1 for w in width.values() if w >= 9.5)
    print(f"   active broadband licenses: {len(ids)}; 6 MHz: {six}; 10 MHz: {ten}")

if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--since', default=(dt.date.today() - dt.timedelta(days=7)).isoformat())
    a.add_argument('--key', default=os.environ.get('ECFS_KEY', 'DEMO_KEY'))
    a.add_argument('--uls', action='store_true')
    o = a.parse_args()
    print("ATEX tracker, run", dt.date.today(), "for changes since", o.since)
    ecfs(o.since, o.key); fedreg(o.since); edgar(o.since); tgpp()
    if o.uls: uls()
