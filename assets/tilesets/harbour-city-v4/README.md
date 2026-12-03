# Pokémon Opal — Harbour City V4

Targeted refinement of V3's Harbour Bridge. The larger V3 Sail Hall (192×144) and green/cream passenger ferry (80×112), small props, water and quay artwork remain unchanged. No cars, vehicle roads or lane markings.

## Bridge changes

The bridge retains its 224×160 (14×10) source canvas and metatile placement matrix, but now uses a low-rise, narrow open steel truss (near/far chords visibly separated, discrete diagonal bracing), slender sandstone pylons, and a two-cell-wide pedestrian deck. Native art takes space on the existing grid rather than scaling pixels. No wide solid curved steel tube.

- Two uninterrupted pedestrian rows: local y=80..111, map rows 5 and 6, all 14 columns, elevation hint 3.
- Row 7 is now front rail/fascia/stone structures, blocked rather than walkable.
- Repeatable 16×80 landward approach: rows 1–2 walkable at elevation 3, row 3 blocked rail/fascia; row 4 ordinary dry flagstone at elevation 0.
- Bridge metatile IDs and source coordinates preserved from V3; **update the collision/elevation layout to match the new walkable rows** rather than simply reusing existing V3 movement settings.
- There is no actual bridge movement/warp event or playable map connection configured.

## Secondary banks

Both use H&S 2.0.6 non-RRPM HNS layout, pinned to `167aa6d537b109bb229c231ddce4616974c4da71`, primary `gTileset_Johto_General_Hns`.

- `gTileset_Opal_HarbourCityV4_Hns`: hall + ferry + common waterfront, 284 metatiles, 384/384 raw patterns. City bank is unchanged from V3 except its versioned name.
- `gTileset_Opal_HarbourBridgeV4_Hns`: bridge + approach + ferry + common waterfront, 311 metatiles, 281/384 raw patterns. 103 free raw slots.
- All 141 mask IDs and terrain words/graphics/palettes unchanged; same IDs for ferry and common props in the two banks. Hall/ferry/other props are byte-identical indexed source sprites versus V3.

See `previews/bridge_comparison.png` for V3 vs V4 and `previews/bridge_precinct.png` for actual native rendering. `previews/opera_precinct.png` shows the untouched city assets. Layout JSON and map binaries are demonstration layouts only. All 16px mask families retain N=1,E=2,S=4,W=8,NE=16,SE=32,SW=64,NW=128 (diagonals gated by adjacent cardinals).

Install via `python install_hns.py /path/to/pokehns-expansion` and then `--apply`; new banks coexist with V3. `python repack_native.py /path/to/harbour-city-v4` repacks edits to indexed sprites without changing their footprint. Native graphics and palettes tested with the actual pinned H&S converter; no ROM build or emulator test performed. See `validation.json`.
