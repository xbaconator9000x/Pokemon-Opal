# People legendary — GBA battle art v1

Original Psychic/Fighting concept adaptation, based on the approved People v4 concept direction. This is handcrafted pixel-coordinate artwork, not an automatic downscale of the concept illustration. First pass for artistic review; shiny moonstone colours are a proposal.

- `front_1.png`, `front_2.png`: 64×64 indexed battle frames; `front.png`: 64×128 vertical sheet (frame 1 above frame 2).
- `back.png`: 64×64 cropped player-side rear view, facing upper-right; crop at lower edge.
- `_shiny.png`: identical index data with a replacement 16-entry palette. `normal.pal`, `shiny.pal`: JASC; `.gbapal`: 32-byte little-endian BGR555 palette files.
- `icon_1.png`, `icon_2.png`: 32×32 indexed party frames; `icon.png`: 32×64 vertical sheet. All use source Heart & Soul shared icon palette 4, `iconPalIndex = 4`. No separate shiny party icon. `icon_shared_pal4.pal` preserved verbatim; `.gbapal` is compiled to its hardware values.
- All gameplay PNGs are indexed PNG colour type 3, bit depth 4, with transparency index 0; max 15 visible colours, no alpha gradients or antialiasing. All `.4bpp` files are raw 8×8 tile-order graphics, with low nibble first, and have passed round-trip validation. Uncompressed sizes: 2048 bytes per 64×64 frame, 4096 bytes per 64×128 sheet, 512 bytes per icon frame, 1024 bytes per icon sheet.
- `People_GBA_Preview.png`: inspection image, not game data; nearest-neighbour enlargement and native-size samples.
- `validation.json`: mechanical verification report. Actual ROM/emulator integration has not yet been tested. Follower sprites are not included in this battle/icon pass.

Shared icon palette upstream source: https://github.com/PokemonHnS-Development/pokehns-expansion/blob/167aa6d537b109bb229c231ddce4616974c4da71/graphics/pokemon/icon_palettes/pal4.pal

The drawing source is included in the archive with the source icon palette. Running `python draw.py` from the archive root regenerates the files in `pack/` (requires Pillow and DejaVu fonts for the preview). The palette's exact index ordering is preserved.
