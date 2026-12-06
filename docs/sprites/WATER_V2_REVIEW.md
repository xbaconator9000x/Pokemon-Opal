# Approved water starter V2 review

Reviewed Platy, Typus and Thorpus in order from the [approved archive](https://github.com/xbaconator9000x/Pokemon-Opal/blob/10baae88d6a4e31103c0c9b0166d1c72287ae188/assets/archives/Gondara_Water_Starter_Full_With_Followers_V2.zip), Git blob `72896c37d2f4cdcb8139911d027da11922651760`, 133 entries, ZIP SHA-256 `951090321294550643f5daa98fb6cd202284b14c36b651cd4a7517be30dc07d5`. Tested against original GBA pokemonHnS at `751823abaf677020bcd72c45fe3e7cb2b8a576e4`. The disposable ROM SHA-256 was `e22ecacdd12d741d45b7ade4f27266af071e7f1c57f84b51a55f7839891f91a6`. No original sprite pixels were changed.

## Format and importer

All three forms have indexed 4bpp front, two-frame animated front, foreground back, two-frame party icon and six-cell 32×32 follower strip. The pinned graphics importer recreated all five uncompressed graphics binaries per form byte-for-byte. Both 32-byte battle palettes per form matched the engine's compiled outputs. Shiny follower geometry uses identical indices. The three follower visible heights are exactly 16, 21 and 30 pixels in each of six poses. The battle and follower palettes are identical per species, which suits the original engine's dynamic follower palette loader. All three party icons use shared icon palette slot 0, the matching original source palette.

The archived JASC battle palette files use LF line endings. This importer rejects those as direct input. Converting only the disposable test copies to CRLF yielded bytes identical to the archived hardware palettes. A deployment handoff should normalize line endings in a separate packaging candidate or use the verified hardware palette files. The approved archive remains untouched.

## Native visual and emulator review

Original Battle fronts and cropped backs, normal and shiny, were displayed in mGBA 0.10.5 for all three forms. Their small, medium and large stage scale progresses cleanly. The backs enter from the foreground, retain identifiable anatomy and crop through the bottom edge. Thorpus keeps its approved broad rear view and two-frame front source. The real party screen displayed Platy, Typus and Thorpus with the shared icon palette. The shiny party still uses the same species icons as designed.

A compact indoor pass in New Bark player house showed all three followers in south, north, west and mirrored east. They walked, stopped and restarted by the dining furniture and crossed the doorway to town and back. The 30-pixel Thorpus occupied a standard 32×32 follower cell and remained visible indoors. The observed contacts and perspective fit the approved size and camera decisions. No objective art correction was identified.

Private evidence is saved as `water-battle-review.png` (Library `libfile_8689f1a0dde081919c8457c3e5162e46`) and `water-indoor-review.png` (Library `libfile_0c9db4fc44ac819189678609d882b3b5`). Both are unscaled mGBA frames. They remain private because the screenshots include upstream game art.

## Open checks

The compiled two-frame animation source was verified, but this pass did not establish a pixel-perfect screenshot match for every live second front frame. Shiny overworld was verified by indices and palettes, without an independent shiny indoor route. Party icons were shown in game using the shared palette. Footprints and final species integration are still open. The disposable test used Pidgey, Spearow and Taillow species slots and remains outside production assets.
