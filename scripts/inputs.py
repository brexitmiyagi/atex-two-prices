import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
I = {r['key']: float(r['value']) for r in csv.DictReader(open(os.path.join(DATA, 'inputs.csv')))}
def rows(name):
    return list(csv.DictReader(open(os.path.join(DATA, name))))
