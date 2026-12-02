# People — Heart & Soul sprite set, v2 candidate

Original Psychic/Fighting legendary. The improved v2 front candidate is preserved pixel-for-pixel; the rest of the assets are new pixel-art interpretations converted into exact indexed engine assets. Proposed pale moonstone shiny is not yet approved. This is an artistic candidate, not an integrated ROM.

## Source layout
Copy `graphics/pokemon/people/` into the Heart & Soul source graphics directory once the species is registered (the final species name/identifier remains open). Canonical source filenames match actual Heart & Soul species directories:
- `anim_front.png` — 64×128, two 64×64 frames stacked in order.
- `back.png` — 64×64 cropped rear view, lower edge crop.
- `normal.pal`, `shiny.pal` — 16 entries, 15-bit BGR555 hardware compatible. Normal and shiny use identical index data.
- `icon.png` — 32×64, two 32×32 frames using actual upstream shared icon palette **0**; set `iconPalIndex = 0`. No shiny-specific icon.
- `overworld.png` — 192×32 horizontal strip: south idle, south step, north idle, north step, west idle, west step. `SIZE_32x32`; use standard mirrored-east animation table, 32×32 metadata and `-mwidth 4 -mheight 4`. Ground anchor row 29. Whole frame order preserved in raw file, not sheet-wide tile interleave.
- `overworld_normal.pal`, `overworld_shiny.pal` — separate follower palettes. Exact shiny index identity; no additional east frames.
- `footprint.png` — original 16×16 1-bit indexed two-colour footprint.

`supplemental/` includes individual normal/shiny PNGs, raw 4bpp tile data, 32-byte binary palettes and the actual shared icon palette. Individual 64×64 frames: 2048 bytes, animation sheet 4096 bytes, individual 32×32 frames 512 bytes, icon sheet 1024 bytes, follower strip 3072 bytes.

`validation.json` reports independent native dimensions, indexed PNG IHDR, palettes, transparent index 0, index identity and bit-for-bit raw tile round-trips. `People_HNS_Preview.png` displays the actual native assets with nearest-neighbour magnification. No in-ROM/emulator testing or species registration has been performed. Follower perspective visually compared against source Lucario, Machoke and Gallade frames; these existing sprites are not included or copied. Artistic approval is still needed.

Upstream reference commit: https://github.com/PokemonHnS-Development/pokehns-expansion/tree/167aa6d537b109bb229c231ddce4616974c4da71/graphics/pokemon

Engine palette source: https://github.com/PokemonHnS-Development/pokehns-expansion/blob/167aa6d537b109bb229c231ddce4616974c4da71/graphics/pokemon/icon_palettes/pal0.pal

## Upstream converter verification
The exact upstream `gfx.c`/`util.c` were compiled with a small verification harness. All 25 4bpp images, the footprint and five palettes match the engine converter's output byte-for-byte (31 checks). The full PNG-aware gbagfx CLI could not be built here because libpng development headers are absent; the engine's actual tile/palette encoding functions were tested directly on independently decoded PNG index bytes. The full ROM still requires species registration and emulator verification.

Source drafts and the rebuild script are preserved alongside the repository version. The downloadable pack contains the canonical graphics directory, supplemental assets and the validation evidence; source drafts are not game assets.
