# Gondara — ROM base and sprite standard

Status: agreed with project owner, 1 December 2026; follower perspective refinement agreed 2 December 2026 (Australia/Brisbane).
Use these requirements for all original Gondaran Fakemon and regional forms. Preserve already approved designs and shiny colours; do not redesign or recolour unrelated assets when correcting a specific view.

## Project direction
- Gondara is an Australia-inspired original regional Pokédex / ROM hack.
- Technical base: Pokémon Heart & Soul 2.0 (the GBA open-source hack based on pokeemerald-expansion), not the Nintendo DS HGSS games and not unmodified Emerald.
- Official source: https://github.com/PokemonHnS-Development/pokehns-expansion
- Water starter line: Platy (Water), Typus (Water/Poison), Thorpus (Water/Poison).
  - Platypus inspiration; progression from cute quadruped to stocky venomous quadruped to a bipedal assassin-lifeguard/swimmer.
  - Thorpus has wetsuit-like dark fur, an aqua mullet, prominent purple weapon-like spurs.
  - Approved shiny palette: bronze/golden colours with cyan/teal highlights and spurs; retain exact approved palette files.
- Fire starter concept: Tasmanian devil, Fire/Dark final typing; front-heavy muscular quadruped, distinctive Tasmanian devil muzzle, deceptively cute dark eyes, prominent fangs/underbite, fire vortices.
- Grass starter concept: kookaburra, Grass/Fairy final typing with Levitate; trickster character, expressive distinctive face, Australian character.
- Regional concept: male Gondaran Kangaskhan (Normal/Fighting, no pouch, powerful tail and kicking stance). Kangoru is the Normal-type baby; breed a male and female Kangaskhan together for an egg. Do not invent unconfirmed stats or evolution mechanics.

## Battle sprites and party icons
For every species, provide:
- Two individual 64 × 64 front battle frames and one 64 × 128 vertical combined front animation sheet (frame 1 above frame 2).
- One 64 × 64 player-side back sprite: close-up cropped rear view, not a full-body turnaround. Crop naturally through the lower edge; preserve identifiable anatomy.
- One 16-entry indexed normal battle palette and one 16-entry indexed shiny battle palette. Index 0 is transparent; max 15 visible colours across all battle views of the species. GBA BGR555-compatible colours.
- Separate shiny PNGs for both front frames, combined front animation and cropped back, with identical pixel indices to their normal versions.
- Two 32 × 32 party icon frames, supplied individually and as a 32 × 64 vertical sheet. Heart & Soul uses a shared species-based icon palette for normal and shiny Pokémon, not a shiny-specific party icon.
- Heart & Soul has six shared icon palettes, selected by species iconPalIndex; use the correct palette from the source rather than battle palettes. Existing water starters use index 0.
- Supply source PNGs, JASC-PAL palette files, compiled 32-byte .gbapal files, uncompressed tiled .4bpp graphics and a labelled preview.
- Provide a shared footprint where appropriate. The previous water starter pack does not contain footprints yet.
- Battle asset file sizes: one 64 × 64 frame 2048 bytes; two-frame sheet 4096 bytes; icon sheet 1024 bytes.
- Format-validate PNG dimensions, indexed palettes, transparency, colour count, matching normal/shiny indices and raw tile round-trips. ROM/emulator integration still requires actual testing.

## Following Pokémon: verified Heart & Soul 2.0 standard
- Standard frame canvas: 32 × 32 pixels (even for small creatures; visible art can be smaller).
- Exceptional oversized species: 64 × 64 pixels per frame (e.g. Lugia); avoid unless justified. Most species use 32 × 32.
- Standard: six frames in a single horizontal strip in exactly this order, zero-based:
  0. South/down idle (facing camera)
  1. South/down alternate step
  2. North/up idle (back facing camera)
  3. North/up alternate step
  4. West/left idle
  5. West/left alternate step
- East/right is mirrored from west by the engine. For asymmetry, append east idle and east step as frames 6 and 7, with sAnimTable_Following_Asym.
- Standard complete sheet: 192 × 32 px or 384 × 64 px for oversized. Asymmetric: 256 × 32 or 512 × 64 px.
- 4bpp, 16 palette entries, index 0 transparent, 15 visible colours max. Normal and shiny use identical pixel indices and separate overworld palettes. Heart & Soul configuration OW_PKMN_OBJECTS_SHARE_PALETTES is FALSE; do not assume the battle palette is used.
- Core filenames: overworld.png, overworld_normal.pal, overworld_shiny.pal. Also provide shiny reference PNG and compiled palette/raw assets when delivering comprehensive packs.
- GBA raw size: 512 bytes per 32 × 32 frame, 3072 bytes for six frames, 4096 bytes for eight; 2048 bytes per 64 × 64 frame, 12288 bytes for six, 16384 bytes for eight.
- Native build rule: -mwidth 4 -mheight 4 for 32 × 32, or -mwidth 8 -mheight 8 for 64 × 64. Use corresponding SIZE_32x32 or SIZE_64x64 and matching frame-table macro.
- Standard animation table sAnimTable_Following. The engine handles mirroring, walking/bobbing, speeds, shadows and Poké Ball transitions; no extra frames needed for these. Select suitable SHADOW_SIZE and TRACKS metadata.
- Align feet/ground contact consistently near row 29 in 32 × 32 frames, with two transparent rows below as a starter-line reference (not a universally enforced engine limit).
- Measured Heart & Soul reference visible art heights: Mudkip 16 px, Marshtomp 18 px, Swampert 24 px. Project owner approved exact Gondara sizes: Platy 16 px, Typus 21 px, Thorpus 30 px, all 32 × 32 canvases. All six normal and shiny frames validated at these heights.
- Preserve normal and shiny design signatures at miniature scale. Keep original sprite geometry and map palette indices deliberately, not with uncontrolled recolouring.


### Mandatory artistic perspective standard (2 December 2026)
- Follow the elevated, orthographic overworld camera of Heart & Soul 2.0.6, not eye-level miniature battle-sprite views. The 40-degree camera used for the first redraw is an artistic guide, not a measured engine value.
- South: crown and upper surfaces prominent, vertically foreshortened limbs and torso; feet should read as standing on the same ground plane.
- North: reveal the crown, back, shoulders and upper tail surface where anatomically appropriate; conceal the face.
- West/east: true lateral world-facing direction viewed from above; show the tops of the head/body/tail, stagger near and far legs and feet, and avoid a flat eye-level profile.
- Maintain a consistent foot/ground anchor, silhouette, scale and head anatomy across each idle/step pair; movement should primarily affect limbs, not jitter the entire character.
- Compare the actual indexed frames at native scale (and integer magnification) beside analogous Heart & Soul follower species before approving any new design. Reference actual original files, not battle sprites or only a technical spec.
- Test on an actual overworld map in the native engine before declaring artistic/ROM integration acceptance. A neutral mock grid provides preliminary comparison, not proof of in-game compatibility.
- Redraw original designs only; the reference sprites establish perspective, scale and technical format, not a basis to copy existing character art.

## Source references
- https://github.com/PokemonHnS-Development/pokehns-expansion/blob/master/src/pokemon_icon.c
- https://github.com/PokemonHnS-Development/pokehns-expansion/blob/master/src/data/object_events/object_event_anims.h
- https://github.com/PokemonHnS-Development/pokehns-expansion/blob/master/src/data/object_events/object_event_pic_tables_followers.h
- https://github.com/PokemonHnS-Development/pokehns-expansion/blob/master/include/config/overworld.h
- https://github.com/PokemonHnS-Development/pokehns-expansion/blob/master/src/event_object_movement.c
- https://github.com/PokemonHnS-Development/pokehns-expansion/blob/master/spritesheet_rules.mk
- https://github.com/PokemonHnS-Development/pokehns-expansion/blob/master/docs/tutorials/how_to_new_pokemon.md#4-overworld-data-v19-onwards

## Approved water starter assets
- Complete battle sprite set: `Gondara_Water_Starter_Complete.zip`
- Preview: `Gondara_Water_Starter_Complete_Preview.png`
- Updated complete battle + follower sprite set: `Gondara_Water_Starter_Full_With_Followers.zip`.
- Follower preview: `Gondara_Water_Follower_Preview.png`.
- The original follower pack is format-validated: all six follower frames per species, matching shiny indices, exact ground row 29, 3072-byte tiled sprites, and unchanged approved battle assets. Footprints and actual ROM integration/testing remain outstanding.


### Revised follower sprites (V2)
- Complete pack: `Gondara_Water_Starter_Full_With_Followers_V2.zip`
- Preview: `Gondara_Water_Follower_Preview_V2.png`
- Native-scale comparison: `Gondara_Water_Follower_Comparison_V2.png`
- Platy, Typus and Thorpus follow the new elevated perspective, retain the exact 16/21/30 px visible heights and unchanged normal/shiny palette files. All 18 4-bit indexed frames, shiny index identity, row-29 anchoring and raw tile round-trips were verified. All unrelated battle/icon assets were preserved byte-for-byte.
- This is the latest working follower art revision, not yet verified in a running ROM. Footprints remain outstanding.
