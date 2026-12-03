# Pokémon Opal — Harbour City V5

Targeted return to the earlier preferred Harbour Bridge silhouette. V3/V4 Sail Hall (192×144), green/cream passenger ferry (80×112), small props, water and quay artwork remain unchanged. No cars, vehicle roads or lane markings.

## Bridge changes

- 224×112 pixels (14×7 map cells), down from 224×160 (14×10). Single substantial blue-grey steel arch, stepped edges, triangular braces, square-capped integrated sandstone towers, flagstone pedestrian walkway and rails. Broad flat material planes, no rivet microtexture.
- Two uninterrupted logical walk rows: local y=48..79, map rows 3 and 4, all 14 columns, elevation hint 3. Ten walkable tower cells carry the tower art on the normal foreground layer (layer 0), the flagstone floor on the bottom; other free cells use covered layer 1. This permits the player to pass behind the foreground pylon silhouettes, subject to in-game movement/priority verification.
- Repeatable 16×64 approach; two walkable rows at elevation 3. `structures.json` and bridge precinct layout give the new placement/collision/elevation.
- The bridge source `sprites/harbour_footbridge.png` represents the upper sprite layer; `sprites/harbour_footbridge_composite.png` is the standalone visual composite (not a repack target).
- **Remap any existing V4 bridge layout**: bridge-specific IDs and footprint change. The included demonstration places its deck at the same world rows as V4. Common waterfront and ferry IDs are preserved. No playable connection or warp is configured.

## Secondary banks

H&S 2.0.6 non-RRPM HNS layout, pinned to `167aa6d537b109bb229c231ddce4616974c4da71`, primary `gTileset_Johto_General_Hns`.

- `gTileset_Opal_HarbourCityV5_Hns`: hall + ferry + common waterfront, 284 metatiles, 384/384 raw patterns. City bank is unchanged visually from V4.
- `gTileset_Opal_HarbourBridgeV5_Hns`: bridge + approach + ferry + common waterfront, 272 metatiles, 305/384 raw patterns (79 free).
- All 141 masks, terrain words/graphics/palettes unchanged. All common IDs through 0x33B retained. Hall, ferry and other props are byte-identical indexed source sprites versus V4.
- All 16px masks retain N=1,E=2,S=4,W=8,NE=16,SE=32,SW=64,NW=128 (diagonals gated by adjacent cardinals).

See `previews/bridge_comparison.png` (V4 vs V5), `previews/bridge_native.png`, and `previews/bridge_precinct.png` for native rendering.

Install via `python install_hns.py /path/to/pokehns-expansion` and then `--apply`; the new banks coexist with V4. `python repack_native.py /path/to/harbour-city-v5` repacks edits to indexed sprites without changing their footprint. Native graphics and palettes tested with the pinned H&S converter; no ROM build or emulator test performed. See `validation.json`.
