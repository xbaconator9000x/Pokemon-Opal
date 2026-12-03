# Pokémon Opal — Harbour City V3

Expanded original native pixel-art waterfront landmarks for H&S 2.0.6 non-RRPM HNS layout (pinned source commit `167aa6d537b109bb229c231ddce4616974c4da71`). This version changes perspective and map-cell footprints, rather than enlarging existing pixels or making a high-resolution texture. No cars, vehicular roads or lane markings.

| Asset | V2 canvas (cells) | V3 canvas (cells) |
|---|---|---|
| Sail Hall | 128×96 (8×6) | 192×144 (12×9) |
| Harbour footbridge | 192×112 (12×7) | 224×160 (14×10) |
| Passenger ferry | 48×64 (3×4) | 80×112 (5×7) |
| Landward bridge approach | 16×64 (1×4) | 16×80 (1×5) |
| Lamps, bollards, life ring, baths ladder | original | unchanged |

Sail Hall uses staggered front and rear sails, a visible top terrace, short front facade and 16px entrance at x=96..111, y=112..127 (local cell 6,7; stair/entry cell 6,8). The pedestrian bridge has twin offset steel arch ribs, projected front and rear sandstone pylons, and two fully continuous walk rows at local rows 5–6 (y=80..111); central span of row 7 is also walkable. Approach cells rows 1–3 allow access at recommended elevation 3. The ferry recreates the previously approved original green-and-cream design at a larger native size, with roof, funnel, mast, curved deck and railing, large windows and life ring. It is static scenery, not an animated vehicle object.

## Two compatible secondary banks

The enlarged structures cannot all fit into the same 384-metatile/384-raw-pattern secondary bank. Use the city precinct bank for the hall, ferry and waterfront; bridge precinct bank for the bridge, ferry and waterfront. Both preserve 145 native terrain IDs (including all 141 masks), and share identical IDs for the props and ferry. The city bank is full on referenced raw patterns (384); the bridge bank uses 329. Versions V1/V2 remain separate. New landmark footprints and reordered IDs mean V2 maps using these structures require remapping; do not silently substitute these banks on an existing layout.

- `gTileset_Opal_HarbourCityV3_Hns`: 284 metatiles, hall + ferry + common assets
- `gTileset_Opal_HarbourBridgeV3_Hns`: 311 metatiles, bridge + approach + ferry + common assets
- Both use HNS primary `gTileset_Johto_General_Hns`, layout_version=hns, six secondary palette slots 7–12.

## Use

`previews/opera_precinct.png` and `previews/bridge_precinct.png` show exact native tile composites (2× nearest neighbour). Layout JSON / map binaries are demonstration grids, not installed levels. Set the appropriate secondary per map; the two precincts can be connected by ordinary map connections after testing. Use the updated `structures.json` matrices and recommended collision/elevation; null cells are background, not placeholders to place. `autotiles.json` / corner proof retain every inner and outer corner (N=1,E=2,S=4,W=8,NE=16,SE=32,SW=64,NW=128, diagonals gated by cardinals). Existing waterfront materials and accepted small props remain the V2 originals.

Run `python install_hns.py /path/to/pokehns-expansion` for dry run, then `--apply` to install both new secondary banks. No existing maps, versions or headers outside the versioned registration block are replaced. Run `python repack_native.py /path/to/harbour-city-v3` for changes to existing indexed sprites (no dimension, palette, or footprint changes without revising the structure matrices).
See `validation.json` for verified native packing; ferry gameplay, warp, map connections, ROM build and emulator playtesting remain to be done.
