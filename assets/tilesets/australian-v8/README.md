# Pokémon Opal — Australian outdoor tilesets V8

Targeted flower-art revision for H&S 2.0.6 non-RRPM HNS layout, pinned to source commit `167aa6d537b109bb229c231ddce4616974c4da71`.

## Native colour audit

The stock 16×16 flower metatile 0x004 uses **six opaque art colours**, excluding its grass background: three petal colours and three leafy colours. V7 bottlebrush used ten. The V8 original bottlebrush sprite uses exactly the six stock art palette colours, with two elongated red inflorescences rather than reproducing the stock flower silhouette. Outlined red masses, coherent fill, a few light pixels and compact green leaves replace scattered tone changes.

The golden wattle keeps its original canopy, trunk and golden spherical blossom clusters; V8 reduces nine colours to seven (three gold, three vegetation, one ground shadow). Both bushland and country-town wattle use this design. No other sprites change, including eucalyptus, pandanus, grass tree, Queenslander and rainwater tank.

See `flower_colour_audit.json` for measured native colour populations and `previews/flower_colour_comparison.png` for the stock/V7/V8 comparison at identical 5× nearest-neighbour scale. The stock flower is included only as a reference in the preview, not a new sprite.

## Native continuity

- 16×16 map cells, 8×8 graphics tiles, 4-bit indexed PNG; H&S primary split at 640. Six secondary palette slots 7–12.
- All 530 metatile IDs, 329 masks, terrain graphics, attributes, and map layouts retained from V7. Three source sprites changed; only three exclusively sprite-referenced palette slots changed across the four banks.
- Repack using `python repack_native.py /path/to/australian-v8` after editing indexed sprites under `sprites/`. Keep the native grid and source palettes (index 0 transparent).
- Dry run `python install_hns.py /path/to/pokehns-expansion`, then `--apply`. Use the matching V8 secondary and `gTileset_Johto_General_Hns` primary; layout_version=hns. No existing maps overwritten.
- View `previews/V8_in_context.png`, individual area layouts, species comparisons and raw metatile catalogs; inner/outer corner proofs retained.
- See `validation.json` for native packing, pinned gbagfx conversion and installer checks. No full ROM or emulator test performed.
