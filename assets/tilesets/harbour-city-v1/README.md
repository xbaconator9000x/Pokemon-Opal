# Pokémon Opal — Harbour City V1

An original Australian-inspired harbour for Heart & Soul 2.0.6, using the same **non-RRPM HNS layout** and native scale as Opal's Australian V4 banks. This is a separate secondary bank, not a replacement for Australian V4. There are no cars, roads, asphalt, lane markings, or vehicle-specific infrastructure. The bridge and quay are pedestrian spaces.

## Included artwork

| Asset | Native canvas | Mapping notes |
|---|---:|---|
| Sail Hall | 128 × 96 px (8 × 6 metatiles) | Original ivory shell roofs, sandstone podium and stair entry. Doorframe is exactly 16 × 16 px at local x=64..79, y=64..79; entry cells (4,5), (4,4), zero-based. |
| Harbour Footbridge | 192 × 112 px (12 × 7) | Slate-blue steel arch; sandstone pylons; two uninterrupted 16 px wide rows of pedestrian flagstone at local y=48..79. Railings and piers are outside the route. |
| Bridge approach | 16 × 64 px (1 × 4) | Repeat horizontally on both ends. Walk rows 1–2 align with main bridge rows 3–4. |
| Harbour ferry | 48 × 64 px (3 × 4) | South-facing green-and-cream passenger ferry, static map graphic. |
| Heritage lamp | 16 × 32 px | Stone and timber-deck variants. |
| Timber / sandstone bollards | 16 × 16 px each | Timber bollard also has a timber-deck variant. |
| Lifering and bath ladder | 16 × 16 px each | Life ring on quay or pier; bath ladder over water. |
| Quay, promenade, pier | 16 × 16 px | Three original 47-mask families, with straight edges, convex and concave corners, isolated ends, branches, and fill. |
| Harbour water, flagstone, grass, timber pier fill | 16 × 16 px | Static gently patterned blue water, pedestrian paving, park grass matching the HNS primary grass palette, pier flooring. |

The texture and scale were checked against the pinned H&S Cherrygrove stock house and Opal V4 Queenslander at identical native resolution. The roof surfaces are substantially visible, with front-facing walls, and the pedestrian bridge deck is seen from above. These are original fictional landmark interpretations, not copies of H&S artwork or literal replicas of the real structures.

## Preview

- `previews/harbour_city_in_context.png`: the actual assembled native metatile words decoded with their palettes, alongside stock HNS primary tree cells.
- `previews/native_scale_comparison.png`: stock Cherrygrove house excerpt, original Opal Queenslander, Sail Hall and ferry at the same 4× integer scale.
- `previews/harbour_city_native.png`: all-secondary demonstration without stock primary props.
- `previews/corner_proof.png`: all 141 terrain masks and IDs.
- `previews/example_layout.json`, `previews/example_map.bin`: 34 × 23 demonstration, including suggested map collision and elevation. Context variant uses ordinary primary IDs for trees.
- `sprites/*.png`: individually editable, transparent indexed native art; `palette_design.json` holds the six secondary palettes.

## Native compatibility

H&S upstream: `PokemonHnS-Development/pokehns-expansion`, commit `167aa6d537b109bb229c231ddce4616974c4da71` (H&S 2.0.6). Layout: HNS, not RRPM. Primary: `gTileset_Johto_General_Hns`. Secondary: `gTileset_Opal_HarbourCityV1_Hns`.

- Primary split 640 graphics / 640 metatiles; secondary 384 graphics / 384 metatiles.
- 384 of 384 graphics patterns (full bank; no spare graphics slots); 290 of 384 metatiles (IDs `0x280–0x3A1`).
- 128 × 192 four-bit indexed native PNG; six secondary palettes 7–12, 15 opaque colors per palette plus index 0. All eight 16-bit tile words per metatile use legal indices and flip flags.
- All 13 JASC palette sources supplied; slots 0–6 are the pinned primary reference data.
- Actual H&S `gbagfx` compiled from the pinned source converted the PNG to a 12,288-byte 4bpp file, byte-identical to an independent packer. All 13 BGR555 palette conversions matched independent encoding. All 145 sprite-backed metatiles round-tripped to the exact indexed sprite pixels. All 141 masks are present and unique within their families.
- Dry-run and apply tested with the authentic pinned source headers and primary reference; repeat run is idempotent. No ROM build or emulator run has occurred.

## Install & mapping

1. `python install_hns.py /path/to/pokehns-expansion` previews the registration. Use `--apply` to install alongside existing banks. The installer checks the primary file hashes and active HNS split; it refuses to overwrite a different directory.
2. In Porymap, use the HNS layout version, primary `gTileset_Johto_General_Hns` and new secondary `gTileset_Opal_HarbourCityV1_Hns`.
3. Use `data/tilesets/secondary/opal_harbour_city_v1/structures.json` to stamp the landmark cell IDs in order; null entries are surrounding terrain. `metatiles.json` includes recommended collision metadata (0 free, 3 blocked). See demonstration layout for a full arrangement.
4. Bridge main rows 3 and 4, and approach rows 1 and 2, are normal-behavior covered-layer pedestrian tiles. Connect horizontally without gaps, map them at land elevation 3 and collision 0; rail, truss and pier cells remain blocked. Do not permit surfing underneath unless separate elevation logic and art are added.
5. Hall's center stair/door cells align with the native map grid; place and test the warp yourself. The rest of the structure is blocked. Ferry transport/boarding events and bath ladder interaction are not implemented. The ferry and bath ladder are static artwork.
6. The three 47-mask systems use N=1, E=2, S=4, W=8, NE=16, SE=32, SW=64, NW=128. Diagonal bits only count if both adjoining cardinal bits are set. Quay is land-side paving over water; promenade is flagstone over grass; pier is wooden decking over water. When quay meets pier, use linked cardinal adjacency; when quay meets park grass/promenade, treat both as land at the shore. See demo for joins. Porymap smart brushes are not automatically configured.
7. The supplied example map binary is for layout testing only. It encodes ID/collision/elevation in the pinned HNS native format; no map or warp is registered by the installer. Test map collision, occlusion, warps, elevation and graphics in an actual ROM before release.

## Rebuild and validate

`python build_tileset.py` regenerates native graphics, metadata, example map and secondary palette sources from the included native artwork (Pillow and numpy). It packs identical and mirrored 8 × 8 patterns to fit the single graphics bank. `python validate_hns.py --gbagfx /path/to/pinned/gbagfx` checks the compiled native formats, reference geometry, 47 masks, and example map. See `validation.json` for this build's results. Preview images that include stock references are inspection-only and not imported into the installed bank.

No earlier Opal assets or existing maps have been overwritten.
