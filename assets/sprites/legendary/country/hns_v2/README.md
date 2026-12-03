# Yartamuti — native Heart & Soul art V2

Ground/Rock · Country Guardian · target BST 580. Development name coined from Adnyamathanha *yarta* (land/Country) and Yamuti; cultural consultation and permissions remain outstanding. V2 responds to owner's feedback that V1 battle art was insufficiently faithful and that this legendary may justify the larger follower format. V1 is preserved.

## Artwork
- Reworked battle views from the original approved sandstone megafauna illustration using a new original pixel-art study. The study is not imported: it is independently reduced to the native 64×64 frame geometry using palette-constrained area votes, then corrected at the actual native pixel grid (eye highlights, separate incisors, toe clusters, opal seams and isolated colour noise). Broad elongated body, curving strata, pronounced muzzle/shoulder and cropped rear three-quarter head/haunch.
- Retain the proposed slate-blue shiny palette, unchanged V1 party icon/footprint and both separate V1 follower palettes. Party icon index 0 shared between normal and shiny.
- Redraw the accepted V1 follower geometry at 1.5× physical character size, directly rasterised on the native 64×64 grid with one-pixel selective contours and revised opal clusters. This is not a nearest-neighbour 2× enlargement. Visible bounds: south 40×40, north 37×41, west 44×39. All six frames grounded at row 62, zero-based. The engine mirrors west for east.
- Compare the approved original concept and V1/V2; artwork remains pending owner artistic approval.

## Native formats, source and integration
Pinned non-RRPM Heart & Soul 2.0.6: PokemonHnS-Development/pokehns-expansion commit 167aa6d537b109bb229c231ddce4616974c4da71.
- Battle front (64×128 = two 64×64 frames), back (64×64) and icon (32×64 = two 32×32 frames) are unchanged in format. Footprint 16×16, 1bpp.
- Oversized follower: 384×64 horizontal sheet, S0/S1/N0/N1/W0/W1, 12,288 bytes of 4bpp raw graphics. Use `-mwidth 8 -mheight 8`, `overworld_ascending_frames(gObjectEventPic_Yartamuti, 8, 8)`, and `SIZE_64x64`, `sAnimTable_Following`. Suggested `SHADOW_SIZE_M` and `TRACKS_FOOT` match Groudon's actual registration. Do not use the V1 32×32 frame table with this sheet.
- This exact oversized configuration is verified in pinned Groudon and Lugia species data, follower frame table and spritesheet build rules. Reference visible sizes in original files: Groudon south/north 30×38, west 47×36; Lugia variable 30–44 wide by 34–40 tall. Only original Yartamuti assets are included. Existing game sprites were used to check size/perspective, not copied.
- All normal/shiny indexed PNGs 16 physical palette entries, index 0 transparent, ≤15 visible colours; pairwise identical indices. Palette files are 32-byte hardware BGR555. Separate following palettes.
- Copy relevant source PNG and JASC-PAL files from graphics/pokemon/yartamuti/ into an H&S decomp at integration. Species registration, battle offsets, map clipping/tile behaviour and runtime test are outstanding. The 64×64 canvas consumes 2048 raw bytes per frame, four times the 32×32 option. V1 remains available as fallback.

## Validation
26 native PNGs parsed and format-validated. All seven raw graphics (including the oversized sheet and footprint) plus five .gbapal palettes match independently encoded bytes and upstream WriteTileImage/WriteGbaPalette compiled from pinned H&S gbagfx. Full PNG CLI not tested (libpng development headers absent); no running ROM/emulator test. V1 icon and footprint PNG/raw bytes and shiny/follower palette bytes independently confirmed unchanged.

Rebuild: `python source/draw_v2.py` (Pillow, numpy); `python source/preview.py`. The original reference study is included in source/pixel_art_study.png, generated for the owner's original character. To re-validate compile source/verify_core.c with pinned upstream gfx.c, util.c, jasc_pal.c and include path tools/gbagfx, then `python source/validate.py /path/to/core`.

Prompt summary: original approved sandstone Diprotodon concept, coarse retro pixel clusters, 2 front three-quarter battle poses and cropped rear view; flowing ochre bands rather than cuboid armour, long broad muzzle, paired incisors, small ears, three step escarpments, turquoise opal eyes/hip seam; restricted palette, no ground shadow, no existing character assets. Built-in image generation was used for the source study, and native rasterisation plus manual pixel touchups for the actual game art.
