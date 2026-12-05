# Which channel bandwidths 3GPP defines for band 106 (896-901/935-940 MHz).
# Download the specs first into data/3gpp/ (URLs in data/record_checks_2026-12-05.csv):
#   36101-k10.zip (LTE, TS 36.101 V20.1.0) and 38101-1-k10.zip (NR, TS 38.101-1 V20.1.0), unzipped.
import os, re, glob, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data', '3gpp')
def rows(docx):
    x = zipfile.ZipFile(docx).read('word/document.xml').decode('utf8')
    for r in re.findall(r'<w:tr[ >].*?</w:tr>', x, flags=re.S):
        yield [''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', c)) for c in re.findall(r'<w:tc>.*?</w:tc>', r, flags=re.S)]
for f in sorted(glob.glob(os.path.join(D, '36101-*_s00-07.docx'))):
    for c in rows(f):
        if c and c[0].strip() == '106' and c[1:3] == ['Yes', 'Yes']:
            print("LTE band 106 channel bandwidths (1.4/3/5/10/15/20 MHz):", c[1:7])
for f in sorted(glob.glob(os.path.join(D, '38101-1-*_s00-05.docx'))):
    for c in rows(f):
        if c and c[0].strip() == 'n106' and len(c) > 3 and c[1] == '15':
            print("NR n106 channel bandwidths at 15 kHz SCS (5/10/15/... MHz columns, '3' = 3 MHz):", [x for x in c[2:] if x])
