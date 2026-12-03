# Pokémon Opal — Australian outdoor tilesets V4

V4 is a targeted perspective and proportion pass on V3, not another terrain or art-direction overhaul.

## Review

- `previews/V3_V4_perspective_comparison.png`: before/after at identical 4x integer pixel scale.
- `previews/V4_native_art.png`: the full native indexed art collection, enlarged 2x with nearest-neighbour scaling.
- `previews/V4_in_context.png`: the same four demonstration layouts as V3, rendered against the pinned H&S primary.
- Separate editable 4-bit indexed sprite PNGs in `sprites/<bank>/`.
- `previews/V4_corner_proof.png` and the complete 47-shape catalogs retain the V2/V3 terrain proof.

## Targeted changes

| Asset | V3 | V4 |
|---|---|---|
| Ghost gum | 32 x 48 canvas; 15 px shadow width | Same canvas; crown extends downward, foreshortened exposed trunk, 21 px shadow width |
| River red gum | 48 x 48 canvas; 46 x 37 visible extent; 15 px shadow width | Same canvas; 46 x 43 visible extent, wider 28 px shadow, overhead canopy and shortened trunk |
| Queenslander | 64 x 64 canvas; about 10 x 12 door frame, 27 px roof depth | Same canvas; 16 x 16 door frame, 14 x 14 inner panel, 33 px projected roof depth, aligned entrance |

The house entrance frame is at x=32..47, y=35..50, with the stairs directly below in the third metatile column (zero-based x=2, y=3). The deliberately asymmetrical position fits the four-wide footprint and leaves the doorway aligned to one map cell. Set collision, movement and warp events as appropriate in Porymap; no new map warps or in-game behavior were configured. Actual collision/elevation, occlusion and door movement need playtesting.

The bushland gum and Queenslander palettes retain V3 colours. The two gum-exclusive palettes in the Red Centre and Country Town banks were adjusted to retain warmer regional foliage while restoring cream bark. No unrelated palette changed. All other native art, every unmodified metatile word, secondary raw tile pattern referenced by an unmodified metatile, and all palettes referenced by unmodified metatiles were verified identical to V3. Coastal bank graphics are unchanged. All 530 metatile IDs, attributes, and 329 terrain transitions / seven 47-mask sets remain intact.

## Install

Compatible source: Heart & Soul 2.0.6 (non-RRPM HNS layout), upstream commit `167aa6d537b109bb229c231ddce4616974c4da71`. The primary is `gTileset_Johto_General_Hns` with graphics/palette hashes pinned in `primary_reference_sha256.json`.

1. `python install_hns.py /path/to/pokehns-expansion` plans registration. Add `--apply` to add the V4 banks alongside prior versions. No maps or V3 files are overwritten.
2. Configure HNS layout and the corresponding secondary: `gTileset_Opal_BushlandV4_Hns`, `gTileset_Opal_RedCentreV4_Hns`, `gTileset_Opal_TropicalCoastV4_Hns`, or `gTileset_Opal_CountryTownV4_Hns`.
3. Existing V3 maps can be tried with the corresponding V4 bank without renumbering. Verify entrance approach and warp location for the newly offset Queenslander stairs.
4. Set map collision/elevation and player priority. Test in emulator.

The mask tables use N=1, E=2, S=4, W=8, NE=16, SE=32, SW=64, NW=128. Diagonal bits count only when both adjoining cardinals are set. Shoreline metatiles sit on land-side cells; water fill sits in water cells. This does not automatically configure Porymap smart brushes.

## Validation

- All four 128 x 192, four-bit indexed secondary PNGs were converted with the **actual H&S pinned source gbagfx** compiled against libpng. Every 12,288-byte 4bpp result agreed with an independent encoder; all 52 palette conversions agreed with independent BGR555 packing.
- Native palette, tile and metatile indices fit the HNS limits. All inherited terrain IDs and attribute bytes matched V3, including the 47-mask lookup tables. All unmodified sprite PNGs matched V3 byte-for-byte.
- The corrected entrance is sampled into precisely 16 x 16 native pixels, with the inner 14 x 14 area checked for the dark door wood palette.
- The three edited native designs were visually reviewed at identical scale with the V3 source sprites and in the four preview maps. Original V3 art was retained as the design reference; the enlarged concept was sampled to exact native indexed dimensions.
- See `validation.json` for quantitative results. No ROM was built or tested in an emulator.
