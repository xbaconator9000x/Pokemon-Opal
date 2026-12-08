# Opal timber boardwalk path brush

This low timber deck paints like the dry-creek brush: 47 canonical eight-neighbour
masks for caps, edges, inside and outside corners, turns, junctions and solid
fill. Paint adjacent rows for a two-tile-wide section, or fill further for a
landing. The round-log trim and cast shadow follow the actual perimeter, not the
individual tile edges. Planks have staggered butt joints every 8 or 16 px;
log trim stays low and uses the existing brown shades. No log is drawn down
the middle of widened decking.
The worn leaf track remains a separate brush.

The artwork uses the same 16×16 metatile grid and the exact existing Ilex fig
palette (no added bank). Stock Route 47/48 bridge timber and caps were the style
reference; their cliff, water, railing and movement effects are not reused.
The overlay is on the lower visual layer; its map collision, elevation and
behaviour are unchanged. No production integration or editor install is included.

## Paint and rebuild

- `log-out/brush-rules.json`: lower-case hex mask to native metatile ID.
  Bits (least to most significant) are N, E, S, W, NE, SE, SW, NW. Ignore diagonal
  bits unless both adjacent cardinal neighbours are painted. Keys above 0xff are
  optional low-contrast texture variants, not additional geometry.
- `python paint_ascii.py example-path.txt log-out/brush-rules.json` emits a
  JSON grid. A # is deck and a . leaves the map unchanged. Set the low ten bits
  of each painted map word to its ID; preserve the high six bits. This fixture
  expects Ilex grass as its base; extend the layer encoding deliberately before
  using it on another terrain or at different elevations.
- `HNS_SOURCE=/path/to/Heart-and-Soul python boardwalk.py rebuilt` rebuilds the
  assets against the included fig baseline and Heart & Soul source pinned to
  751823abaf677020bcd72c45fe3e7cb2b8a576e4. Requires Python, NumPy and Pillow.

QA: exercised all 256 raw masks, checked four inside corners and a solid
5×5 join, verified the exact palette and gbagfx byte parity, then walked a
1→2→1 width change, a tight turn and eight tiles north in the disposable
native Ilex map. All three movement traces match their fig-only controls.
The routes start at (43,10), (56,27) and (64,23), respectively. Screenshot comparison is at 240×160, native 1×. ROMs and saves are
not included.
