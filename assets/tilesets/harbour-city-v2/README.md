# Pokémon Opal — Harbour City V2

This version restyles the V1 landmarks and props at their original native footprints to better match the relatively flat, economical H&S visual language. No cars, roads, asphalt, or lane markings. The harbour is pedestrian-only.

## Native assets and changes

| Asset | Native canvas | Change |
|---|---|---|
| Sail Hall | 128 × 96 (8 × 6 metatiles) | Same original sail silhouette above the podium, cleaner continuous contours, broad ivory/cool shadow planes, flat glass and simpler sandstone facade and stairs. Doorframe remains x=64..79, y=64..79, with entry cells (4,5) and (4,4). |
| Harbour footbridge | 192 × 112 (12 × 7) | Simplified steel arch, solid stepped-cap sandstone pylons and reduced railing detail. Two complete unobstructed pedestrian rows at local y=48..79. |
| Bridge approach | 16 × 64 | Repeatable, matches the flagstone deck. |
| Passenger ferry | 48 × 64 | Original south-facing green-and-cream passenger design, flat roof planes, four large glass panes, simple hull and lifering. |
| Heritage lamp | 16 × 32 | Reduced material shade steps, same mapped cells. |
| Bollards / lifering / bath ladder | 16 × 16 | Simplified colours and shared silhouette; dock and stone variants remain. |
| Three 47-mask terrain families | 16 × 16 | Original quay, promenade and pier geometry, every ID and corner retained. Flagstone highlights collapsed into base colour; mortar contrast reduced. Timber highlights and mortar reduced. Water and grass colours unchanged. |

The footbridge deck shares the exact flagstone base and seam colours with surrounding quay paving. The new art is original native pixel design rather than a detailed illustration. The stock H&S house excerpt in the comparison preview is for inspection only, not a new tile asset.

## Native HNS continuity

- Heart & Soul 2.0.6 non-RRPM HNS layout, pinned source commit `167aa6d537b109bb229c231ddce4616974c4da71`.
- Primary: `gTileset_Johto_General_Hns`. Secondary: `gTileset_Opal_HarbourCityV2_Hns`.
- Native indexed PNG 128 × 192, four-bit, six secondary palette slots 7–12.
- **332/384** referenced secondary raw patterns; 52 slots now available compared with the full V1 bank. 290/384 metatiles, IDs `0x280–0x3A1`, unchanged native IDs, attributes, structure placements, collision recommendations, and 141 mask lookups. All 145 non-sprite-backed metatiles' words and protected graphics are unchanged; deliberate shared paving/wood palette recolours affect their appearance only.
- Actual pinned HNS gbagfx produced byte-identical 12,288-byte 4bpp output versus an independent encoder; all 13 BGR555 palette conversions verified. All 145 original sprite-backed metatiles decode to the precise native indexed sprite art. All original mask, layout, collision and elevation arrays remain intact.
- The installer dry run, apply and idempotent repeat passed on authentic pinned source headers and primary files. No full ROM build or emulator test was performed.

## Previews and installation

See `previews/style_comparison.png`, `previews/harbour_city_in_context.png`, `previews/corner_proof.png`, and the native metatile catalog. All previews use actual native pixels. The stock trees visible in context are ordinary primary-bank references.

1. Run `python install_hns.py /path/to/pokehns-expansion` for the registration preview, then use `--apply` to install V2 alongside V1. No existing maps or banks are overwritten.
2. Select HNS layout version, the pinned primary and Harbour City V2 as secondary. Existing V1 maps can use V2 without metatile renumbering.
3. Structure matrices and suggested collision are under `data/tilesets/secondary/opal_harbour_city_v2/`. Bridge rows 3 and 4 and approach rows 1 and 2 remain pedestrian walk cells at elevation 3. Other structure cells remain blocked as in V1.
4. Hall entrance, ferry, baths and map movement events still require configuration and emulator playtesting. No ferry animation or warp registration is implemented.
5. The example layout and map binary under `previews/` retain their original numeric map IDs and collision/elevation values. The three 47-mask systems maintain N=1, E=2, S=4, W=8, NE=16, SE=32, SW=64, NW=128; diagonals only count if both cardinal bits are present. Smart brushes are not configured automatically.

## Repacking

The native baseline, original terrain and individually editable indexed sprites are included. `python repack_native.py /path/to/harbour-city-v2` re-packs only sprite-backed upper layers using available raw tile slots, preserving all other words and protected patterns. It replaces the V1 pack-from-scratch builder for this style-only revision; V1 still contains its original generation script. `palette_design.json` is the complete current secondary palette set.

`python validate_style.py /path/to/harbour-city-v2 /path/to/previous-v1 --gbagfx /path/to/pinned/gbagfx` compares continuity with V1 and verifies native format. See `validation.json` for the results and visual detail metrics.
