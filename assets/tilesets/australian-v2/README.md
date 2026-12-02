# Pokémon Opal — Australian outdoor tilesets V2

**A source-templated revision, separate from V1.** Built against Heart & Soul 2.0.6, commit `167aa6d537b109bb229c231ddce4616974c4da71` of [pokehns-expansion](https://github.com/PokemonHnS-Development/pokehns-expansion/tree/167aa6d537b109bb229c231ddce4616974c4da71). This revision preserves actual H&S shapes, textures, flips, layers and tile-index references for existing native terrain, cliffs, forest and roofing. No upstream raw pixel graphics are repackaged in the new secondary tilesheets; the runtime reads them from the installed H&S primary.

## Review first
- `previews/V2_in_context.png`: four original review layouts, rendered at 2× with nearest-neighbour scaling and the real H&S primary.
- `previews/V2_corner_proof.png`: joined paths and shorelines with convex/concave corners, holes, T/cross junctions, narrow runs and ends.
- Each `*_47.png`: all 47 variants, with hex metatile ID / hex neighbour mask. Each `*_catalog.png`: the complete bank.
- The individual scene PNGs are 1× actual pixels; the accompanying JSON lists the metatile IDs. They are visual tests, not playable maps.

## What's included

| Secondary bank | Metatiles | Raw 8×8 patterns | New Australian identity |
|---|---:|---:|---|
| Bushland | 142 | 92 | Ochre trail, grassy billabong bank, eucalypt-tone native forest, ghost gum, river red gum, wattle, grass tree, tussock, bottlebrush |
| Red Centre | 159 | 44 | Red soil, sandstone cliff and ledge variants assembled from H&S rock templates, red-ground rock overlays, spinifex, dry grass tree and gum |
| Tropical Coast | 150 | 29 | Turquoise reef water, sand-to-water and grass-to-water banks, sand-to-grass trail, pandanus, coastal grass and coral clusters |
| Country Town | 79 | 92 | Dirt lanes, native roof tiles in galvanised-metal colours, original raised veranda, rainwater tank, wattle, gum and grass tree |

The count includes geometry variants, not 530 separate art motifs. Seven 47-mask families form 329 of those metatiles. The sand trail is included as a convenient complete native template family. The small new botanical/architectural overlays use the H&S scale, upper-left lighting, sharp colour clusters and native shadows. These original silhouettes still need a human style pass if exact artist-level consistency is required.

## Exact source templates

The original 13 canonical configurations use the **complete** listed H&S 16×16 metatile words; only the palette bank changes where a recolour is appropriate. Remaining configurations combine the corresponding 8×8 quadrants of those native pieces, preserving both layer words and flip bits.

| Family | 3×3 convex/edge/centre template source IDs | Four concave source IDs (NW, NE, SW, SE) |
|---|---|---|
| Rough dirt | D0 D1 D2 / D8 D9 DA / E0 E1 E2 | FE FF 106 107 |
| Sand over grass | D3 D4 D5 / DB DC DD / E3 E4 E5 | 102 103 104 105 |
| Land over water | 10C 10D 10E / 114 115 116 / 11C 11D 11E | 125 126 12D 12E |

All IDs refer to `gTileset_Johto_General_Hns`. The source `12B` supplies the water fill. `metatiles.json` identifies every referenced source ID (or the four quadrant source IDs) and every original overlay. Both grass-side and sand-side banks are **painted on land cells adjacent to water**; additionally paint the supplied corresponding full-water metatile on water cells. Do not confuse the sand centre with the water fill. This follows the native H&S shore geometry. One-cell-wide path strips are intentionally narrow due to native edge insets; wider two/three-cell routes look like stock H&S maps.

The mask bits are N=1, E=2, S=4, W=8, NE=16, SE=32, SW=64, NW=128. Diagonal bits are meaningful only when both adjoining cardinal bits are present. `autotiles.json` maps each normalized mask to a decimal native metatile ID, available for tooling or manual selection; this does not automatically configure a particular Porymap smart brush. The catalog prints IDs and masks in hexadecimal.

## Install on compatible source
1. Back up or branch your checkout; this package **does not** replace V1 files.
2. `python install_hns.py /path/to/pokehns-expansion` checks the pinned primary art and palettes and active HNS split. Add `--apply` for the new bank registration. It refuses conflicting bank files.
3. Choose HNS layout version, primary `gTileset_Johto_General_Hns`, and one of `gTileset_Opal_BushlandV2_Hns`, `gTileset_Opal_RedCentreV2_Hns`, `gTileset_Opal_TropicalCoastV2_Hns`, `gTileset_Opal_CountryTownV2_Hns` in Porymap. Other primaries will not be compatible without retargeting the template references.
4. Use the catalogs for placement. The house is assembled from `corrugated_veranda_house` (top 4×2 metatiles) above `veranda_lower` (bottom 4×2). Place other sprites using their `x`, `y` metadata.
5. Set collision, elevation and player priority per layout. Water behaviours and grass encounters use native behaviour IDs; no custom animations, warps, event placements, collision or playable maps are supplied. The shore's mixed land/water behaviour follows H&S shallow-water conventions, and needs in-game movement testing.
6. Builders may regenerate all native files and catalogs via `python build.py /path/to/pokehns-expansion --gbagfx /path/to/gbagfx` (Pillow).

## Checks performed
- All 256 neighbour masks normalize to one of the 47 unique supported configurations in **each** family.
- Native 16×16 word format and 8×8 packed four-bit PNG equivalent, tile and palette bounds, layer attributes, and every palette's BGR555 conversion tested with the H&S native `gbagfx`.
- Installer dry run, then two applications to a separate source fixture (including V1) succeeded; second application was idempotent.
- Visually reviewed all four demonstration scenes and edge-case path/water proof. No real game build, Porymap session, animation or player occlusion/collision test was performed.

The original audit inventory in V1 covers 244 source sheets and 1,331 layout records. V2 narrows the art selection deliberately to stronger Australian-specific additions rather than more weak decorative props. V1 stays archived.
