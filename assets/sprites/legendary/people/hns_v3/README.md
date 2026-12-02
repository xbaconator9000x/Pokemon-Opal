# People — Heart & Soul artistic refinement v3

Status: revised art candidate, awaiting owner approval; not a running ROM. User requested reworking the animation, color clustering and follower perspective after direct comparison with Heart & Soul assets. This retains the approved black-opal Psychic/Fighting concept and the same palette index roles. Body grays have been adjusted for readability. The normal/shiny index geometry is shared; the prior shiny palette remains provisional and is unchanged byte-for-byte. The existing icon.png and footprint.png, shiny.pal and overworld_shiny.pal are all preserved byte-for-byte.

## Native source files
`graphics/pokemon/people/` mirrors the actual Heart & Soul graphics layout: `anim_front.png` (64×128, two 64×64 frames), `back.png` (64×64 cropped), `icon.png` (32×64, source shared palette 0), `overworld.png` (192×32, six consecutive 32×32 frames ordered S idle/step, N idle/step, W idle/step; E mirrored), `footprint.png` (16×16, 1bpp), `normal.pal`, `shiny.pal`, `overworld_normal.pal`, `overworld_shiny.pal`. Index 0 transparent, 16 entries, 4bpp artwork, BGR555 hardware palette. Followers are 27 visible pixels high, anchor row 29. Raw follower data uses 4×4 metatile/frame-major order. `supplemental/` contains individually indexed frames, all normal/shiny previews, raw `.4bpp`, `.1bpp`, and compiled `.gbapal` files.

## Direct audit results
- Distinct battle poses: 1,864 changed pixel positions (v2 had 18). There is no mandated pixel-difference count, so this is diagnostic rather than an engine requirement.
- Opal color-isolation diagnostic: 94/252 isolated opal-colored pixels (37.3%) in v2 vs 60/285 (21.1%) in v3. Smaller figure is a useful cluster-quality indicator, not a universal artistic test.
- Follower pair changes: S 37, N 31, W 47 (previous 83,105,93). Top 24 rows identical within each pair; leg movements are localized. Source reference visual heights for Mewtwo are 27,27,27,27,26,26; the new People follower holds 27 across all frames. Source Lucario, Gallade, Machoke and Mewtwo frames were inspected, not copied.
- 31 converter comparisons: upstream `gfx.c` and `util.c` from Heart & Soul commit `167aa6d537b109bb229c231ddce4616974c4da71` compiled with an independent harness; decoded index data and palettes matched the upstream output byte-for-byte. Full PNG CLI and ROM/emulator integration not tested.
- Follower camera and artistic quality are visual judgments, not guaranteed by the mechanical checks. User approval remains necessary.

`People_HNS_v3_Preview.png` is a nearest-neighbour preview of the actual native indexed assets. `People_Walking_v3.gif` is a visual animation inspection only. `validation.json` records exact metrics and per-file checks. `source/` on GitHub preserves the generated artwork drafts, exact prompts, technical conversion script, prior palette and local verifier harness. The download archive contains actual assets, previews and verification report, not enlarged artwork drafts.

Upstream source: https://github.com/PokemonHnS-Development/pokehns-expansion/tree/167aa6d537b109bb229c231ddce4616974c4da71
