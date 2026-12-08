"""Paint a #/. boardwalk sketch to a JSON grid of native metatile IDs."""
import argparse
import json
from pathlib import Path
from brush import KEYS, neighbors

def paint(rows, rules):
    if not rows or not rows[0] or any(len(row)!=len(rows[0]) or set(row)-set('#.') for row in rows):
        raise ValueError("Use a nonempty rectangle of '#' (deck) and '.' (no deck).")
    if not all(f'{k:02x}' in rules for k in KEYS):
        raise ValueError("Brush is missing canonical metatiles.")
    cells={(x,y) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='#'}
    return [[rules[f'{neighbors(cells,x,y):02x}'] if (x,y) in cells else None
             for x in range(len(rows[0]))] for y in range(len(rows))]

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mask',type=Path)
    p.add_argument('rules',type=Path)
    a=p.parse_args()
    print(json.dumps(paint(a.mask.read_text().splitlines(),json.loads(a.rules.read_text())),indent=2))
