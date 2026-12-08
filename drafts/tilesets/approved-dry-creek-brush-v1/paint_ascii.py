"""Convert a rectangular #/. brush sketch to a grid of metatile IDs."""
import argparse, json
from pathlib import Path
from brush import neighbors
def paint(rows,rules):
    assert rows and rows[0] and len({len(r) for r in rows})==1 and all(set(r)<=set('#.') for r in rows)
    cells={(x,y) for y,row in enumerate(rows) for x,c in enumerate(row) if c=='#'}
    return [[rules[f'{neighbors(cells,x,y):02X}']['metatile'] if (x,y) in cells else None for x in range(len(rows[0]))] for y in range(len(rows))]
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mask',type=Path);p.add_argument('rules',type=Path)
    a=p.parse_args()
    print(json.dumps(paint(a.mask.read_text().splitlines(),json.loads(a.rules.read_text())),indent=2))
