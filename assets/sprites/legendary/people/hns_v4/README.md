# People legendary — Heart & Soul V4
**Status:** checked art candidate, awaiting owner approval; not yet integrated into a running ROM.
Psychic/Fighting; retains the black-opal superhero design, three swept-back crest blades, gem shoulder and forearm armour, chest stone, gold eyes, and psychic hand effect. V1–V3 remain unchanged.

## What changed from V3
- The original two distinct front poses preserve their silhouette and anatomy. Opal highlights are grouped into larger aqua, magenta and warm-coloured facets; the eye is deliberately highlighted.
- New cropped rear three-quarter battle view: the camera sees the back and near shoulder, the far shoulder/arm are narrower, and the head faces upper-right. No full-body rear sprite.
- Six hand-authored native 32×32 follower frames. Broad visible crown and shoulder tops, shorter torso/limbs, north face concealed, true west-facing lateral direction from above. Feet are depth-staggered on the side view and idle/step movement is localized. East is mirrored by the engine.
- Redrawn party icon uses the exact shared Heart & Soul icon palette 0 rather than a custom battle palette.
- The provisional shiny battle and overworld palettes, and the footprint, are preserved byte-for-byte from V3. Normal colours are modestly tuned to contrast darker opal facets against charcoal.

## Native source and supplemental assets
`graphics/pokemon/people/` contains `anim_front.png` (64×128, two 64×64 frames), `back.png` (64×64), `icon.png` (32×64), `overworld.png` (192×32, six 32×32 frames: S idle/step, N idle/step, W idle/step), `footprint.png` (16×16 1bpp), and the four normal/shiny JASC palettes. All 4bpp PNGs have 16 physical entries and transparency at index 0. The follower is 27 pixels tall on all six frames, anchor row 29.
`supplemental/individual/` includes separate frames and shiny references with identical pixel indices; `supplemental/compiled/` contains raw GBA tile graphics and 32-byte BGR555 palettes. The full follower sheet is frame-major (4×4 tiles per frame). The icon uses `iconPalIndex = 0`; use the same icon for shiny. `People_HNS_v4_Preview.png` renders the actual assets without interpolation and includes native 1× samples. The GIF toggles the actual walking frames.

## Pre-delivery verification
- Re-read the project standards `docs/Gondara_Sprite_and_ROM_Base_Standard.md` and `docs/FOLLOWER_STANDARD.md`.
- Independently decoded each PNG, verified indexed IHDR depth, actual palette size, index zero transparency, per-view shared palettes, dimensions, shiny index identity, follower frame order/anchors and raw tile round-trips. The shared icon palette is identical to upstream `graphics/pokemon/icon_palettes/pal0.pal`.
- Compiled the pinned upstream `WriteTileImage` and `WriteGbaPalette` functions and compared all 26 graphics and 5 palettes against an independent encoder. **31/31 byte matches**. Full gbagfx PNG CLI was not compiled because the local libpng development headers were missing; ROM build and emulator testing were not conducted.
- Compared actual indexed V4 (native and integer magnification) against analogous upstream Lucario, Gallade, Machoke, Mewtwo sprites using their true source palettes. Original reference sprites were inspected only, not copied or bundled.
- V4 review: lower-left front pose, expressive yellow eye, grouped opal colour clusters, naturally cropped asymmetric three-quarter back, more elevated follower camera and foreshortened proportions, crown/back surfaces, true lateral direction, compact stable footsteps. This is a qualitative design assessment, not an engine certification. Owner approval remains outstanding.
- Opal same-colour isolated-pixel diagnostic across the two battle frames: V3 107/609 (17.57%); V4 80/609 (13.14%), using the same four-neighbour definition for both versions. This measures clustering, not universal art quality.
- Front-frame differences: 1863 positions; follower pair differences S 22, N 25, W 45, with the first 23 rows unchanged in each pair and consistent row-29 ground anchor.

Detailed exact results: `validation.json`. See `source/` for the native authoring, packaging and upstream converter test harness. Repro steps: from this V4 directory, place previous V3 native assets in `../audit/people/` and copy the pinned upstream shared icon palette `pal0.pal` into `../audit/` (the identical palette is also present under supplemental/palettes). Fetch the pinned upstream gbagfx `gfx.c`, `util.c`, `gfx.h`, `util.h`, `global.h` to `../upstream/gbagfx/`; from the parent directory compile with `gcc -O2 -Iupstream/gbagfx v4/source/verify_core.c upstream/gbagfx/gfx.c upstream/gbagfx/util.c -o /tmp/people-gbagfx-check`, then run `python v4/source/draw.py`, `python v4/source/build_pack.py` (Pillow and NumPy). No stock reference art is required to reproduce the original pixel assets.

Upstream: https://github.com/PokemonHnS-Development/pokehns-expansion/tree/167aa6d537b109bb229c231ddce4616974c4da71
