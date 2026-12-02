# People V5.1 — south-facing eye correction

**Scope:** Original People follower redraw using Machoke's walk as a movement and perspective reference. No Machoke pixels, outlines, or artwork are incorporated. V4 battle sprites, back sprite, party icon, footprint, and all battle palettes are untouched. Normal and shiny follower palettes are preserved byte-for-byte. Replace only the `graphics/pokemon/people/overworld.png` from V4 if adopting V5.

## Motion
The actual pinned Heart & Soul source `sAnimTable_Following` uses south 0,1,1,0; north 2,3,3,2; west 4,5,5,4 (six ticks each command); east mirrors west. The first frame is also used for facing/standing. Machoke's two poses are opposite strides, not neutral + lifted foot. V5 uses this observation with original People proportions, crown, body shape, shoulder stone, wrist stone, eyes, and chest stone. The head and shoulder caps are stable; the arm swing and foot depth alternate in the front/rear views, and the lateral step changes both legs/forearms. The two frames' planted feet share row 29. No extra sprite frames are required.

## Files
- `graphics/pokemon/people/`: native six-frame 192×32 4bpp indexed PNG, exact original normal/shiny JASC palettes.
- `supplemental/`: six separate 32×32 frames, their shiny references, shiny sheet, 3072-byte GBA frame-major 4bpp data, 32-byte palettes.
- `People_Walking_v5_1.gif`: animation using the actual four-command frame cycle, all directions with native-scale samples. 100 ms per command approximates six engine ticks.
- `People_Follower_v5_1_Preview.png`: actual indexed art, integer display and native 1× samples.
- `validation.json`: format and timing checks, motion diagnostics against Machoke and V4. Pixel counts are diagnostic, not visual quality requirements.

## Validation
All six frames have 27 visible rows; index 0 transparent; palettes have exactly 16 entries; no more than 15 visible colours; identical normal/shiny indices. Frame-major 4bpp conversion round-trips, and the raw output independently byte-matches the pinned upstream `WriteTileImage` implementation at metatile 4×4. Existing palettes were already converter-tested in V4. Real ROM/emulator testing not performed. Owner's artistic approval still outstanding.

Reference source: https://github.com/PokemonHnS-Development/pokehns-expansion/tree/167aa6d537b109bb229c231ddce4616974c4da71
The exact relevant reference is `graphics/pokemon/machoke/overworld.png`; animation table definitions are in `src/data/object_events/object_event_anims.h`. Reference art is for inspection only and not included here.

Reproduction: place V4 native follower files (and palettes) in adjacent `../old/`; `python source/draw_walk.py ../old`. The validation script uses the reference at `../reference/overworld.png` for diagnostic counts, not for generating art. Fetch the pinned upstream `tools/gbagfx/{gfx.c,gfx.h,util.c,util.h,global.h}` into adjacent `../upstream/`. Compile `gcc -O2 -I../upstream source/verify_core.c ../upstream/gfx.c ../upstream/util.c -o /tmp/people-walk-check`, then `python source/validate_and_preview.py`. Requires Pillow and NumPy.

## V5.1 correction
By owner request, swapped the gold and pale highlight pixels in both south-facing eyes. Exactly eight indices changed across the two south-facing frames; all other pixels, palettes, timing and battle assets remained identical to V5.
