# Opal rainforest understory pilot

A 32×32 tree fern on a short exposed trunk, plus two 16×16 ground ferns
(upright and spreading). The existing fig bank 10 stays byte-identical.
No new palette bank. The boardwalk assets and placements stay unchanged.
The 22 appended 8×8 patterns include only fern art. The sprite PNGs retain
four-bit palette indices, with transparent index zero.

The Wirrawilla photos informed the arching fronds, understory proportions and
proximity to timber; native Ilex shrubs informed contrast and pixel clustering.
The preview places each sprite only on existing grass beside the deck. This is
an art fixture, not an implementation of tree collision or canopy priority:
before production placement, block the trunk footprint where intended and check
the draw order anywhere fronds actually overhang a walkable tile.

From this directory, run `HNS_SOURCE=/path/to/Heart-and-Soul python ferns.py`.
Requires Python, NumPy and Pillow. The included boardwalk base is the log-edge
version, built against Heart & Soul 751823abaf677020bcd72c45fe3e7cb2b8a576e4.
The Ilex layout is a disposable native fixture, not a change to stock or Opal.
`stage_ilex.py` takes a local pinned ROM as a separate input. No ROM, saves or
reference photos are included. `evidence/` holds the mGBA control and variant
traces: trail width change, long northward section, and tight turn.
All variant movement traces match the boardwalk-only controls. Graphics packed
byte-for-byte identically with the stock gbagfx converter. Palette and map
elevation/collision flags are unchanged.
