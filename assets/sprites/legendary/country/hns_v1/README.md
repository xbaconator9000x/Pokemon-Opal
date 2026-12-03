# Yartamuti — native Heart & Soul sprite candidate V1

Ground/Rock · Country Guardian · target BST 580. Owner-selected development name Yartamuti is an original blend of Adnyamathanha *yarta* (land/Country) and Yamuti (the cultural being inspiring the megafauna design). This is not a translation. Cultural consultation and permissions remain outstanding.

## Art
Original native pixel artwork made at target dimensions from the approved sandstone Diprotodon concept: long legs, elongated muzzle, squared incisors, stepped escarpment back, flowing sandstone banding, opal eyes and a restrained vein. No existing character art has been traced or incorporated. Shiny is a proposed slate/blue metamorphic-stone variant with warm opal flash. No shiny-specific party icon, because H&S uses the shared icon palette.

- Front battle animation: 64×128, two 64×64 frames; separate source frames included.
- Back: cropped rear three-quarter portrait, 64×64.
- Party icon: two 32×32 frames, vertical 32×64, H&S shared icon palette **0**.
- Overworld: 192×32, 6×32×32 in S0/S1/N0/N1/W0/W1 order; east mirrored. All six frames ground at row 29. Native frame bounds in validation.json.
- Footprint: 16×16 indexed 1bpp, 32 raw bytes.
- Normal/shiny PNG references use identical sprite indices with a palette swap. Separate normal/shiny following palettes, identical values to battle by design but independent files.
- All normal/shiny battle and overworld sprites use actual 16-entry, 4-bit indexed PNGs, index 0 transparent, ≤15 visible colours. Art is not a resized illustration.

## Source and compatibility
Pinned H&S 2.0.6 source: PokemonHnS-Development/pokehns-expansion commit 167aa6d537b109bb229c231ddce4616974c4da71 (non-RRPM).
Reference scale and camera checked against the pinned original Rhyhorn, Hippowdon and Mamoswine follower sheets using their real normal overworld palettes. These copyrighted reference images are not included in this pack. South/north show upper surfaces; west is lateral and foreshortened. The walking GIF uses the engine's 0,1,1,0 timing (six ticks each, approximately 100 ms), mirrored east.

Copy the PNG and JASC-PAL sources to graphics/pokemon/yartamuti/ at integration time. Use the normal anim_front.png/back.png/icon.png/footprint.png and normal.pal/shiny.pal; for following use overworld.png and separate overworld_normal.pal/overworld_shiny.pal. Register species graphics, set iconPalIndex=0, standard SIZE_32x32 and following animation table, and use overworld_ascending_frames(..., 4, 4). Build the follower .4bpp with -mwidth 4 -mheight 4. Set battle picture offsets and sizes in actual species data after testing on a ROM. Species registration and in-ROM test are **not** completed.

## Validation
26 indexed PNGs checked including 12 individual overworld frames and normal/shiny index equality. Seven raw graphics outputs and five 32-byte BGR555 palettes independently generated, then compared byte-for-byte with WriteTileImage and WriteGbaPalette compiled from pinned H&S gbagfx gfx.c, util.c, jasc_pal.c. The PNG parser used Pillow for the independent packed-row input. Full CLI libpng headers are unavailable in this environment, so a full PNG-to-gbagfx CLI run is not claimed. ROM build/emulator testing and owner artistic approval remain pending.

Rebuild: python source/draw.py; python source/preview.py.
To re-validate using upstream tools, compile source/verify_core.c with the pinned upstream tools/gbagfx/gfx.c, util.c, jasc_pal.c and include path tools/gbagfx; run python source/validate.py /path/to/compiled/core.
