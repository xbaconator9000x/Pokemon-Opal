# Targeted R4 review — alternative art, not production approval

Baseline: draft R3 `7cc9d2bb4d313d4ebd024f274edb2617681c7cc3`, pinned original non-Expansion GBA Heart & Soul `751823abaf677020bcd72c45fe3e7cb2b8a576e4`. Candidates and a reproducible generator are under [`drafts/sprites/targeted-r4`](../../drafts/sprites/targeted-r4/README.md). Approved packs, mechanics, menu palette slots, and main are unchanged.

## Format and build

The generated battle art is indexed 64×64 (animated front 64×128); followers remain indexed 192×32 except oversized Yartamuti 384×64. Script assertions preserve Water and Yartamuti transparency silhouettes and grounded feet. Disposable engine fixtures substituted Pidgey/Spearow/Taillow/Groudon graphics only for testing. Original `make modern` completed for the R4 Water fixture (ROM SHA-256 `8c865458b7e28f5e974f6a9dfb47ea419c129a7a0a759114f60d81efc87e48f9`) and final Legendary fixture (ROM SHA-256 `62df3721748fb57850f94e1ed66271ad27e86c8351f256a7f131f52ed6f1562b`). ROMs and saves are not distributed.

## Visual and emulator review

- **Yulgard:** New rear drawing stages the pinned Mewtwo back's turned head, shoulder gesture, raised hand and foreground crop, without copying its pixels. Actual mGBA battle capture shows a distinct rear silhouette and unchanged opponent/front. Art acceptance remains the owner's judgment.
- **Yartamuti:** Down-facing eye lights and teeth are smaller; internal upper-leg black joins use body shadow. R3's side-only display clearance remains in the disposable fixture. Actual outdoor mGBA down, left and right rest captures and route show no new clipping; oversized indoor hide still occurs. Close moving side contacts from R3 remain a known limitation and are not claimed fixed here.
- **Water:** Platy, Typus and Thorpus follower contours are selectively softer while eyes, palette, transparent extent and ground rows are preserved. Actual mGBA indoor walks were captured for all three through left, right, north, south, stopping, doorway exit and return. These alternatives need owner visual approval, especially Thorpus where more pixels changed. Battle art was not edited.
- **Lifegiver:** The alternate natural frill and irregular pale opal tail tip render in actual normal and shiny mGBA opponent battle frames, with folded animation frame also captured. The actual player-side back has a natural frill but no visible tail tip. Side follower frames also render in actual mGBA; north and south were intentionally unchanged. This is an alternative to R3's luminous membrane, not a replacement decision. The confirmed independent green/gold menu palette fix remains available separately.

The private native-resolution panels contain unmodified upstream game scenery and are excluded from Git. No R4 candidate is promoted to production by these checks.
