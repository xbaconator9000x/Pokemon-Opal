# Pokémon Opal — Australian outdoor tilesets V7

Identity-preserving native pixel-art revision for H&S 2.0.6 non-RRPM HNS layout, pinned to source commit `167aa6d537b109bb229c231ddce4616974c4da71`.

V6's generic crown redesign obscured individual plant silhouettes. V7 starts from V5's original species art, preserving irregular eucalyptus clumps, spreading red-gum branches, the pandanus's strap leaves and stilt roots, the grass tree's flower spike and the wattle's yellow flower clusters. The outback tree has a separate dry multi-stem mallee silhouette composed of the original foliage clusters; the ghost gum retains its slender pale trunk and cool greenery. Country-town ghost gum uses the same original native sprite pixels as bushland for species consistency.

- Selective one-pixel contours, connected small leaf highlights and darker undersides are intended to echo the H&S stock tree's visual language, not copy its silhouette.
- Every editable plant source keeps its V5/V6 canvas size. Bright flower highlights and the country ghost gum's palette change only exclusively sprite-referenced palette slots.
- The Queenslander and rainwater tank are unchanged from V6.
- `previews/species_identity_comparison.png` shows original Opal flora beside an actual H&S stock reference at identical 4× nearest-neighbour scale. `previews/perspective_comparison.png` shows V5/V6/V7 examples. The stock H&S tree reference is only a rendered preview, not a new asset.

## Native continuity

- 16×16 map cells, 8×8 graphics tiles, 4-bit indexed PNG; H&S primary split at 640. Six secondary palette slots 7–12.
- All 530 metatile IDs, 329 masks, attributes, terrain graphics/words and map layouts preserved from V6. Terrain palettes remain untouched. Four new V7 banks installed separately; no existing map overwritten.
- Repack using `python repack_native.py /path/to/australian-v7` after editing indexed sprites under `sprites/`. Keep the native grid and source palettes (index 0 transparent).
- Dry run `python install_hns.py /path/to/pokehns-expansion`, then `--apply`. Use the matching V7 secondary and `gTileset_Johto_General_Hns` primary; layout_version=hns.
- View `previews/V7_in_context.png`, individual area layouts and raw metatile catalogs; all inner/outer corner proofs preserved. See `validation.json` for actual native packing/installer validation. No full ROM or emulator test was performed.
