# Approved dry creek brush
This is the approved native tile art and paint rule source, not a production map change or a PokéBacon installation.

- 47 path masks at 16×16, with all edges, four inside and four outside corner orientations, ends, junctions and a solid bed. Six optional light gravel and silt variants. Paint a wider area with the same brush; a joined row has no internal bank.
- `brush.py` defines shape, colour indices and neighbour rules. `brush-rules.json` is the mask-to-metatile lookup; values above FF are optional detail variants. `atlas.png` is the visual index.
- With Python, NumPy, Pillow and the approved Heart & Soul source at `751823abaf677020bcd72c45fe3e7cb2b8a576e4`, run `python creek.py /path/to/hns-reference red-palette-overrides.json out`. The exporter uses stock art from the supplied checkout rather than including the stock bank here.
- `python brush.py` checks all 256 neighbour-bit combinations. `python paint_ascii.py width-test.txt brush-rules.json` generates a wider-path example. `verification.json` records native converter parity and the two original mGBA playtest traces. Those were private Route 46 fixtures with unchanged collision/elevation and no extra palette bank.
- Before promotion, clone the destination layout and shared tileset descriptors/palette. Recheck stock consumers and borders before assigning IDs and test map transitions on the exact integrated copy. This commit does not replace a stock tileset, merge into the game, or include a ROM, save, or emulator state.
