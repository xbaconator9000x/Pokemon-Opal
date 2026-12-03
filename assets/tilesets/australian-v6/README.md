# Pokémon Opal — Australian outdoor tilesets V6

Native pixel-art perspective revision of V5 for the H&S 2.0.6 non-RRPM HNS layout, pinned to source commit `167aa6d537b109bb229c231ddce4616974c4da71`.

The 14 original plant sprites have been redrawn at their existing native footprints: higher, rounded gum canopies and shorter exposed trunks; flowering wattle/bottlebrush viewed as domed crowns; broad radial pandanus, grass trees and tussocks with foreground leaves wrapping toward the viewer. Existing native palettes and silhouette scale are retained. Queenslander and rainwater tank are unchanged. Neither stock H&S sprite pixels nor high-resolution artwork are copied into these new original sprites. Stock H&S trees in context are primary-bank references for visual comparison.

## Native continuity

- 16 × 16 map cells, 8 × 8 raw tiles, 4-bit indexed graphics, primary graphic/metatile split at 640, palettes 7–12 secondary.
- All 530 metatile IDs, 329 terrain masks, attributes, existing example map IDs, and source-art footprints preserved from V5. The installer registers four new separate V6 banks and does not overwrite V5 or modify game maps.
- Terrain art, paths, water, and every inner/outer mask are unchanged. In-context and catalog previews are decoded from the actual new tile banks and pinned H&S primary.
- Edit individual indexed sprites under `sprites/` (index 0 transparent), then run `python repack_native.py /path/to/australian-v6` to rebuild the sprite-backed upper layers. Keep the sprite palettes and existing grid.
- Use `python install_hns.py /path/to/pokehns-expansion` for dry run, then `--apply` to install. Select the matching V6 secondary and `gTileset_Johto_General_Hns` primary, layout version hns.

See `previews/perspective_comparison.png` for 1:1 size comparisons (all scaled 2× nearest-neighbour), `previews/V6_in_context.png`, the tile catalogs and preserved corner proofs. See `validation.json` for native file validation. Full ROM/emulator integration is not demonstrated.
