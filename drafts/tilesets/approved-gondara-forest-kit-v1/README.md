# Approved Gondara forest kit

This source archive preserves the approved worn leaf-litter track, log-edged
timber boardwalk, small and tall ferns (including the rounded stock-colour
shadows), Route 46–inspired moss boulder and two fallen trunks, and the
wadeable reflective creek. The approved fig and dry creek remain in their own
sibling folders. This archive changes no game maps or tilesets.

| Asset | Source | Rebuild output |
| --- | --- | --- |
| Worn foot track | `foottrack.py`, `TRACK-README.md` | `track/` |
| Timber boardwalk with plank breaks and perimeter logs | `boardwalk.py`, `BOARDWALK.md` | `log-out/` |
| Ferns and their final shadows | `ferns.py`, `FERNS.md`, `SHADOWS.md` | `ferns-out/` |
| Moss boulder and the two felled trunks | `draw_moss.py`, `moss.py`, `BOULDER-REDRAW.md` | `moss-out/` |
| Wadeable creek, reflection and step splashes without Surf | `wet.py`, `WADEABLE-CREEK.md` | `wet-out/` and `art-only/` control |

## Rebuild
Use Python, NumPy and Pillow and set `HNS_SOURCE` to an absolute path to
Heart & Soul at `751823abaf677020bcd72c45fe3e7cb2b8a576e4`. Rebuild the
[approved R5 fig fixture](../approved-wet-tropics-fig-r5/README.md) separately
with the stock gbagfx converter, check its published native checksums, and
copy its generated `native/` directory here. Then run from this folder:

```sh
python foottrack.py track
python boardwalk.py log-out
python ferns.py
python moss.py
python wet.py
sha256sum -c approved-native.sha256
```

All 35 native outputs (seven per approved set) were rebuilt and compared
byte for byte with the reviewed copies. Only source, brush lookup tables,
hashes, and original input/coordinate traces are archived here. No inherited
tileset banks, ROMs, saves, LCD captures or user photos are needed in Git.
The individual notes describe their original bundled builds; the sequence
above replaces the bundled baselines.

## Before use on a real route
The leaf track is an independent branch from the fig base, not part of the
boardwalk → fern → moss → wet-creek chain. Its local IDs can collide with
IDs in the other chain. The brush tables in `brush-rules/` are fixture
IDs, not globally assigned metatiles. Reallocate and deduplicate in the
destination tileset before painting both on one map. The current combined
test bank uses 368/384 padded pattern slots with no new palette colours.
Check the fig crown-cap seam, vegetation/rock/log collision and layer priority,
entries and exits, and reflection clipping beside both small and large
followers in the new layout. The saved wading test is for the two test
placements, not a full route or a guarantee for every follower.
