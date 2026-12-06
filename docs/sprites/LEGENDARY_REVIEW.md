# Existing Legendary sprite review

Reviewed Yulgard, Yartamuti and the solar Lifegiver against the original GBA pokemonHnS revision `751823abaf677020bcd72c45fe3e7cb2b8a576e4`. This is an isolated asset review; no production species, mechanics or approved artwork changed.

## Inputs and provenance

| Form | Exact source | SHA-256 of archive |
|---|---|---|
| Yulgard battle and icon | `Opal_People_HNS_v4.zip` in the Opal baseline `10baae88d6a4e31103c0c9b0166d1c72287ae188` | `02785b839ba7df43f1685a7b03ea89f250902932e74749f8198c22fba231d879` |
| Yulgard follower | `Opal_People_Follower_v5_1.zip` in the same baseline, corrected south-facing eyes | `ee7d4752d74db94ad6c7f85cc65136a368652464728cacd5c054b9c19c6ca529` |
| Yartamuti | `Opal_Yartamuti_HNS_v2.zip` in the same baseline | `11722b0de6e8da62835cc1b8843abec89cf9a795bf98d169988850f00b7b184c` |
| Solar Lifegiver | Privately retained `Opal_Lifegiver_HNS_v2.zip`, open near-white frill | `68b4f63768c911fe60dd000256ef1e2cfc8438df0f5477ef1b34da98b5812c35` |

Yulgard battle-art approval remains unconfirmed. Lifegiver's proposed shiny is also unapproved according to its source README.

## Format and importer

The pinned GBA `gbagfx` reproduced the packed `anim_front`, `back`, `icon` and follower bytes for all three forms. The battle animation output was 4096 bytes; back 2048; icon 1024. Standard followers were 3072 bytes. Yartamuti's follower is six 64×64 cells on a 384×64 sheet, 12288 bytes, and requires `spritesheet -mwidth 8 -mheight 8` plus the original Groudon/Lugia oversized animation and registration pattern. A standard 4×4 follower registration would be wrong.

Yulgard and Lifegiver battle and follower normal palettes match. Yartamuti's follower palette differs from its battle normal palette at 11 of 16 entries. The original dynamic follower loader uses the species battle palette; a runtime follower can therefore render warmer and more saturated than the source follower preview. Resolve the intended palette at integration, then repeat the outdoor review.

**Lifegiver icon registration fails the target-engine palette gate.** Its source specifies icon slot 5, while the pinned `src/graphics.c` embeds only palettes 0, 1 and 2, and `src/pokemon_icon.c` explicitly marks slots 3–5 as unused and invalid. The disposable runtime fixture deliberately registered slot 5 and the party icon appeared electric blue and yellow instead of its intended gold/orange/green. Register its supplied palette in a valid engine slot or remap the icon to an existing shared palette as an isolated, reviewed integration candidate. Do not ship the source slot 5 unchanged.

## Native visual and emulator review

A disposable checkout mapped Yulgard to Pidgey, Yartamuti to Groudon, and Lifegiver to Taillow. The fixture built with the pinned original engine and ran in mGBA libretro 0.10.5. Private ROM SHA-256: `324eade806d95913c2424a56caa1c03771c302dc714a288b6596ee5c73dce99b`. The test did not replace production assets.

Actual battle framebuffers showed both opponent fronts and player-side cropped backs in normal and shiny colours for all three forms. Yulgard's mask and pose, Yartamuti's heavy silhouette and Lifegiver's near-white open frill remained readable at native size. The foreground backs cropped naturally against the battle dialog. The party screen showed the Yulgard and Yartamuti icons and revealed the Lifegiver icon palette defect above. Importer byte checks cover the two-frame strips; this pass did not pixel-match every second animation pose in live frames.

An actual outdoor New Bark route displayed all three normal followers after the player-house doorway. West and mirrored east movement were captured beside the player and house. Yartamuti used its 64×64 oversized registration and appeared substantially larger than the player, as intended. The route's last north-facing still placed the follower behind the house roof, so it is not evidence for an unobstructed north pose or sorting on other maps. South, north, stationary gait and shiny followers were checked in source sheets but not fully accepted in the live route. Keep indoor overlap and additional doorway direction tests open for the Legendary batch. No synthetic render is counted as emulator evidence.

Private native framebuffer panels are retained outside the repository because they contain upstream game art. No ROM, save, screenshot or upstream graphics are published in this review.

## Result and next integration action

- **Format:** battle, icon and follower binary conversion passed; Yartamuti needs oversized registration; Lifegiver icon palette slot 5 is invalid for the pinned engine.
- **Art:** normal/shiny battle composition passed at native size without an objective pixel redraw. Yulgard battle approval and Lifegiver shiny approval remain owner decisions.
- **Emulator:** battle fronts/backs and party icons exercised for all three, outdoor west/east followers exercised. Lifegiver party icon failed visually. Palette intent for Yartamuti follower and unobserved runtime facings remain open.

First fix the Lifegiver icon registration in a separate candidate and inspect its two party frames in the original engine. Choose Yartamuti's follower palette behavior explicitly and repeat its outdoor palette check. Then obtain approval for the two unconfirmed art decisions before integrating any Legendary art.
