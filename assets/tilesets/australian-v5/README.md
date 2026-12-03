# Pokémon Opal — Australian outdoor tilesets V5

V5 is a targeted **native-pixel stylisation** pass on V4. The original Australian designs are retained, but the architecture is rebuilt using flat colour planes, bold single-pixel contours, clean trim and few broad material shades. The detail benchmark is the H&S stock house, rather than an enlarged illustration reduced to pixel size. No original H&S building sprites are copied into the new art.

## Art changes

- **Queenslander:** simplified blue hipped/corrugated roof with wide flat panels, reduced veranda balusters, simple windows and three step bands. 64 × 64 native canvas, existing 16 × 16 entrance frame at x=32..47, y=35..50 and third-column access stairs unchanged.
- **Rainwater tank:** 4 opaque colour groups, three bold rib cues and a clean cylindrical silhouette.
- **Gums and other vegetation:** preserve the native envelopes, shadows, species silhouettes, and existing region palettes. Merge redundant shade steps, clean small isolated foliage colour islands, and retain broader readable leaf clusters rather than removing characteristic plant anatomy.
- Terrain, cliffs, water boundaries, paths, inherited fences, rocks and coral metatile words and used patterns are unchanged from V4. All four original banks, all 530 metatile IDs, all attributes and all 329 autotile mappings are preserved. The only changed V4 palettes are the Country Town exclusive house and tank slots. A total of 73 editable sprite-backed metatiles have been repacked; the other 457 are unchanged.

## Previews

- `previews/style_comparison.png`: H&S stock house comparison-only excerpt, Queenslander, Sail Hall and ferry before/after, at the same native pixel scale. The harbour art is delivered in the separate Harbour City V2 pack.
- `previews/V5_in_context.png`: native map previews decoded from the actual packed metatile data and pinned primary bank.
- `previews/*_catalog.png`: updated native metatile catalogues. The 47-mask corner proofs retain identical V4 terrain geometry and colours.
- `sprites/`: editable four-bit indexed native PNGs for custom art.

## Install

Pinned compatible source: Heart & Soul 2.0.6, non-RRPM HNS layout, upstream `PokemonHnS-Development/pokehns-expansion` at `167aa6d537b109bb229c231ddce4616974c4da71`. The primary is `gTileset_Johto_General_Hns` and its hashes are pinned.

1. Run `python install_hns.py /path/to/pokehns-expansion` for a dry run. Add `--apply` to install V5 banks alongside the earlier versions. No maps or prior banks are overwritten.
2. Use HNS layout version, the pinned primary, and the corresponding secondary:
   - `gTileset_Opal_BushlandV5_Hns`
   - `gTileset_Opal_RedCentreV5_Hns`
   - `gTileset_Opal_TropicalCoastV5_Hns`
   - `gTileset_Opal_CountryTownV5_Hns`
3. Existing V4 layouts can select their corresponding V5 bank without renumbering. Confirm the doorway warp and map movement/elevation in an actual ROM.

## Repacking and validation

`python repack_native.py /path/to/australian-v5` regenerates the upper-layer tile words for editable source-art-backed cells from their indexed sprites, allocating only unprotected raw tile slots; it keeps every other word and all protected raw patterns intact. This is a sprite-layer repacker using the supplied native bank as its baseline, not a from-scratch terrain generator. Use fixed 4-bit indexed source PNGs and palette slots. Previous V4 source files remain separately versioned.

`python validate_style.py /path/to/australian-v5 /path/to/previous-v4 --gbagfx /path/to/pinned/gbagfx` validates continuity and native format. All four bank PNGs converted using actual H&S pinned-source gbagfx and matched an independent 12,288-byte four-bit encoder, all 52 palette conversions matched BGR555 encoding, and every editable sprite-backed cell round-tripped exactly. Dry-run, apply and idempotent repeat were tested against pinned source headers and primary hashes. See `validation.json` for detailed art complexity and native validation metrics.

No full ROM build, emulator test, or new gameplay configuration has been performed.
