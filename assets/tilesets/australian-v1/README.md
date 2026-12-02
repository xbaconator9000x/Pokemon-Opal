# Pokémon Opal — Australian outdoor tilesets, V1

Original pixel art for the non-RRPM Heart & Soul expansion layout format. Four compact **secondary** tilesets, designed to supplement the existing primary rather than replace the graphics for every town and interior.

## Review

Open `previews/Australian_tilesets_in_context.png` to see the original additions assembled over the source H&S grass, path and water. Individual labeled catalogs and 1× native scenes are in `previews/`. The scenes are original demonstrations, NOT maps from H&S, and not playable layouts. They reference the source primary; no upstream graphics are copied into the native tileset banks.

## Source audit

Reference: https://github.com/PokemonHnS-Development/pokehns-expansion/tree/167aa6d537b109bb229c231ddce4616974c4da71 (master, 2.0.6). Inspected all 244 tiles.png sheets (14 primary, 230 secondary), plus 1,331 layout records. Inventory includes every sheet, including six legacy secret base sub-sheets that have no local metatile binaries; each used tileset was rendered with a representative primary and palette mapping where possible. The audit inventory does not claim to exhaustively render every layout/palette pairing or animation. The existing Alola, Ilex/Viridian forests, Safari Zone, Lavaridge/Ember caves, Route 38 farmland, coastal towns and standard H&S general sets cover most generic assets. Reuse them for ordinary trees, bridges, signs, indoor rooms, cave passages, Poké Centers, shops, roads, fences and basic surf water.

Style choices: the H&S source uses a 16×16 logical grid, 8×8 hardware tiles, high-contrast clustered colour ramps, upper-left lighting, shaded south-facing walls, visible roof surfaces, and trees with feet/shadows on the ground. The Australian additions use these broad GBA-era conventions, but intentionally use a muted eucalyptus green, warm ochre and coastal turquoise palette to distinguish the region. No new Indigenous motifs or sacred-site representations are assumed.

## What is included

| Bank | Original asset families | New 16×16 metatiles | Unique 8×8 tile patterns |
|---|---|---:|---:|
| Bushland | Ghost gum, river red gum, golden wattle, grass tree, scrub (2 variants), tussock, smaller grass, sandstone boulder, fallen log, banksia, bottlebrush | 33 | 116 |
| Red Centre | Red earth ground with 16 outer edge masks including center, four inner corners, alternative ground, spinifex, boulder, generic sandstone monolith, left/center/right ledges, dry shrub | 40 | 94 |
| Tropical Coast | Pandanus, mangroves (land + water), reef shallows, three coral types, shell, sandbar, coastal tussock, 19 reef boundary/inset pieces | 42 | 104 |
| Country Town | Raised Queenslander, weatherboard cottage, tin shed, rainwater tank, windmill, wildlife crossing sign, wire fence straights and endcaps | 46 | 152 |

Total: **161 metatiles** (independent regional banks; IDs overlap intentionally).

## Native format

- `layout_version: hns` (not emerald or frlg; those use different split and/or attribute layout).
- Pair with `gTileset_Johto_General_Hns`. Exact primary sheet, metatiles and first seven palettes are pinned by SHA-256 in `primary_reference_sha256.json`. Other primary sets have not been validated.
- Primary occupies tile/metatile IDs 0–639 and palette slots 0–6; secondary occupies IDs 640–1023 and slots 7–12.
- Every `tiles.png` is PNG colour type 3, **4-bit indexed**, 128×192, 384 hardware tiles; padding after the last unique pattern is zero.
- `palettes/00.pal`–`12.pal`: JASC-PAL, 16 entries each. Only slots 7–12 load from the secondary at runtime; slots 0–6 are placeholder zero palettes. Index 0 transparent for overlaid tiles, max 15 visible colours per tile.
- Eight little-endian 16-bit tile references (four per layer) per metatile, with palette-bank index in upper nibble. Two-byte H&S attributes per metatile; normal/covered/split layer modes. Metatiles begin at 0x280. For each scene use only ONE of these secondary banks at once. They are independent regional sets; separate maps may use different banks. Do not connect maps across incompatible secondary graphics without suitable shared-border handling.
- `metatiles.json` gives IDs, asset names, positions within composite art, palette bank, behavior and collision hints.
- Tall grass behavior assigned to tussock and spinifex; coral/reef water uses ocean water behavior. The actual familiar engine grass encounter effects/water behavior are reused; custom animations have not been authored. Static water and windmill are deliberate first-pass art.
- Ground overlays, trees and buildings require collision/elevation assignment per placed map block in Porymap. Upper canopy uses split layering; verify player occlusion in game and set appropriate blocked footprint. Door warps, stair/access geometry, surf access, encounters and animated tiles are not configured by the asset pack. Path/cliff tiles on the other side of a map connection must be checked by the mapper.

## Install (optional, no maps modified)
1. Back up your source tree or make a new branch.
2. Run `python install_hns.py /path/to/pokehns-expansion` for a dry run. It checks the actual H&S primary hashes and the 640/640/7 split. Run with `--apply` to register the four banks and copy source data. It refuses to overwrite differing pre-existing banks.
3. Open Porymap with the H&S project's native configuration. Set a map's primary to `gTileset_Johto_General_Hns`, secondary to one of `gTileset_Opal_Bushland_Hns`, `gTileset_Opal_RedCentre_Hns`, `gTileset_Opal_TropicalCoast_Hns`, `gTileset_Opal_CountryTown_Hns`; layout version HNS.
4. Use the catalogs and JSON IDs to assemble the composite proposals and paint collision/elevation, warp and event data normally. Individual scene JSONs are visual samples, not map.bin.
5. Build and test in mGBA, including canopy priority, door and stairs, surf transition, and encounter movement. Confirm H&S source compatibility with whichever exact Opal branch is selected.

## Rebuild and validation
- `python build_tilesets.py` (Pillow) deterministically reproduces the original artwork, native binaries, palettes and labeled previews.
- `python preview_validate.py /path/to/pokehns-expansion --gbagfx /path/to/gbagfx` validates every index and attribute, produces context previews with the actual source palette and raw tile data, and compares the 12,288-byte 4bpp payload per bank to the H&S converter output. It also compares all 52 JASC palettes to native 32-byte BGR555 output.
- `capacity.json` and `validation.json` record counts and passing checks. The installer was dry-run, then applied to a separate test fixture twice (idempotent). No actual ROM build or in-game test performed, no H&S sources altered in the original checkout.

## Further work
The intended first-pass focus is Australian identity, not replacing a working engine's generic buildings or cave assets. If a specific story map warrants it later, expand sandstone escarpment inner/outer corners and terraces; tropical rainforest fig/paperbark; a jetty and dive transitions; regional architecture variants. Prioritize those based on Opal's actual map layout rather than making hundreds of unused tiles.
